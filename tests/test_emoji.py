from plugin.emoji import remap_content, unlocked_mapping


def test_real_ichihime_mooncake_is_mapped_to_akagi_variant() -> None:
    enabled = list(range(10000, 10009)) + [99990007]
    forward, reverse, indices = unlocked_mapping(200001, 200050, enabled)
    assert forward == {**{500000 + i: 10000 + i for i in range(9)},
                       99990005: 99990007}
    assert reverse[99990007] == 99990005
    assert indices == [14]
    assert 500010 not in forward
    assert 501001 not in forward


def test_contract_emojis_only_when_server_explicitly_unlocked() -> None:
    forward, _, indices = unlocked_mapping(
        200001, 200050, list(range(10000, 10009)) + [10010, 10011, 10012])
    assert forward[500010] == 10010
    assert forward[500011] == 10011
    assert forward[500012] == 10012
    assert indices == [10, 11, 12]


def test_skin_emoji_without_correspondence_is_hidden() -> None:
    forward, _, _ = unlocked_mapping(200001, 200050, [10001, 11001])
    assert forward == {500001: 10001}


def test_same_actual_character_keeps_owned_skin_emoji() -> None:
    forward, reverse, indices = unlocked_mapping(200001, 200001, [10001, 11001])
    assert forward == {10001: 10001, 11001: 11001}
    assert reverse == forward
    assert indices == [997]


def test_old_snapshot_without_enabled_list_only_has_basics() -> None:
    forward, _, indices = unlocked_mapping(200001, 200050, [])
    assert len(forward) == 9
    assert not indices


def test_character_with_missing_catalog_indices_still_has_all_basics() -> None:
    forward, _, indices = unlocked_mapping(200001, 20000126, list(range(10000, 10009)))
    assert forward == {1260000 + i: 10000 + i for i in range(9)}
    assert not indices


def test_new_character_with_shifted_emoji_ids_maps_basics() -> None:
    enabled = list(range(500000, 500009)) + [500010, 501001]
    forward, _, indices = unlocked_mapping(200050, 20000127, enabled)
    assert forward == {**{1270001 + i: 500000 + i for i in range(9)},
                       1270010: 500010}
    assert indices == [10]


def test_new_character_keeps_shared_mooncake_variant() -> None:
    forward, reverse, indices = unlocked_mapping(
        200050, 20000128, list(range(500000, 500009)) + [99990005])
    assert forward[1280000] == 500000
    assert forward[99990005] == 99990005
    assert reverse[500000] == 1280000
    assert reverse[99990005] == 99990005
    assert indices == [14]


def test_new_character_locked_extras_map_to_local_indices() -> None:
    enabled = list(range(10000, 10009)) + [10010, 10011, 10012]
    forward, _, indices = unlocked_mapping(200001, 20000126, enabled)
    assert forward == {**{1260000 + i: 10000 + i for i in range(9)},
                       1260009: 10010, 1260010: 10011, 1260011: 10012}
    assert indices == [10, 11, 12]


def test_shared_variant_remapping_preserves_old_ordinal() -> None:
    assert remap_content('{"emo_id":99990007,"emo":14}',
                         {99990007: 99990005}) == '{"emo_id":99990005,"emo":14}'
