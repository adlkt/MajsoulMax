# 本文件由 tools/gen_proto_stubs.py 生成，请勿手改。
# 运行时实现：动态构建的 proto/liqi_pb2.py（liqi.desc + message_factory）
# 协议数据变化后重跑：uv run python tools/gen_proto_stubs.py

from typing import Any, Generic, Iterable, Iterator, Self, TypeVar

from google.protobuf.message import Message

_T = TypeVar("_T")
_M = TypeVar("_M")


class _ScalarContainer(Generic[_T]):
    """repeated 标量字段（运行时是 RepeatedScalarFieldContainer）。"""

    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[_T]: ...
    def __getitem__(self, index: int) -> _T: ...
    def __setitem__(self, index: int, value: _T) -> None: ...
    def append(self, value: _T) -> None: ...
    def extend(self, values: Iterable[_T]) -> None: ...
    def insert(self, index: int, value: _T) -> None: ...
    def remove(self, value: _T) -> None: ...
    def pop(self, index: int = ...) -> _T: ...


class _MessageContainer(Generic[_M]):
    """repeated 消息字段（运行时是 RepeatedCompositeFieldContainer）。"""

    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[_M]: ...
    def __getitem__(self, index: int) -> _M: ...
    def add(self, **kwargs: Any) -> _M: ...
    def extend(self, values: Iterable[_M]) -> None: ...
    def insert(self, index: int, value: _M) -> None: ...
    def remove(self, value: _M) -> None: ...
    def pop(self, index: int = ...) -> _M: ...


class _Message(Message):
    """所有 liqi 消息类的公共基类，只声明代码实际用到的接口。"""

    DESCRIPTOR: Any
    def __init__(self, **kwargs: Any) -> None: ...
    def SerializeToString(self, **kwargs: Any) -> bytes: ...
    def SerializePartialToString(self, **kwargs: Any) -> bytes: ...
    def ParseFromString(self, serialized: bytes) -> int: ...
    @classmethod
    def FromString(cls: type[Self], s: bytes) -> Self: ...
    def HasField(self, field_name: str) -> bool: ...
    def ClearField(self, field_name: str) -> None: ...
    def Clear(self) -> None: ...
    def CopyFrom(self, other_msg: Any) -> None: ...
    def MergeFrom(self, other_msg: Any) -> None: ...
    def WhichOneof(self, oneof_group: str) -> str | None: ...
    def IsInitialized(self) -> bool: ...
    def ListFields(self) -> Any: ...



class Account(_Message):
    account_id: int
    nickname: str
    login_time: int
    logout_time: int
    room_id: int
    anti_addiction: "AntiAddiction"
    title: int
    signature: str
    email: str
    email_verify: int
    gold: int
    diamond: int
    avatar_id: int
    vip: int
    birthday: int
    phone: str
    phone_verify: int
    platform_diamond: _MessageContainer["Account.PlatformDiamond"]
    level: "AccountLevel"
    level3: "AccountLevel"
    avatar_frame: int
    skin_ticket: int
    platform_skin_ticket: _MessageContainer["Account.PlatformSkinTicket"]
    verified: int
    challenge_levels: _MessageContainer["Account.ChallengeLevel"]
    achievement_count: _MessageContainer["Account.AchievementCount"]
    frozen_state: int
    loading_image: _ScalarContainer[int]
    favorite_hu: _MessageContainer["FavoriteHu"]
    badges: _MessageContainer["Account.Badge"]
    peak_mr_list: _MessageContainer["Account.PeakMrEntry"]
    rank_display_preference: int
    faith: int

    class PlatformDiamond(_Message):
        id: int
        count: int

    class PlatformSkinTicket(_Message):
        id: int
        count: int

    class ChallengeLevel(_Message):
        season: int
        level: int
        rank: int

    class AchievementCount(_Message):
        rare: int
        count: int

    class Badge(_Message):
        id: int
        achieved_time: int
        achieved_counter: int

    class PeakMrEntry(_Message):
        category: int
        season_id: int
        mr: int
        game_count: int
        invitation_confirmed: bool
        rank: int

class AccountAchievementSnapshot(_Message):
    achievements: _MessageContainer["AchievementProgress"]
    rewarded_group: "AccountAchievementSnapshot.RewardedGroupSnapshot"
    version: "AccountAchievementSnapshot.AchievementVersion"

    class RewardedGroupSnapshot(_Message):
        rewarded_id: int

    class AchievementVersion(_Message):
        version: int

class AccountActiveState(_Message):
    account_id: int
    login_time: int
    logout_time: int
    is_online: bool
    playing: "AccountPlayingGame"

class AccountActivityUpdate(_Message):
    mine_data: _MessageContainer["MineActivityData"]
    rpg_data: _MessageContainer["RPGActivity"]
    feed_data: _MessageContainer["ActivityFeedData"]
    spot_data: _MessageContainer["ActivitySpotData"]
    friend_gift_data: _MessageContainer["ActivityFriendGiftData"]
    upgrade_data: _MessageContainer["ActivityUpgradeData"]
    gacha_data: _MessageContainer["ActivityGachaUpdateData"]
    simulation_data: _MessageContainer["ActivitySimulationData"]
    combining_data: _MessageContainer["ActivityCombiningLQData"]
    village_data: _MessageContainer["ActivityVillageData"]
    festival_data: _MessageContainer["ActivityFestivalData"]
    island_data: _MessageContainer["ActivityIslandData"]
    story_data: _MessageContainer["ActivityStoryData"]
    choose_up_data: _MessageContainer["ActivityChooseUpData"]
    simulation_v2_data: _MessageContainer["SimulationV2Data"]
    quest_crew_data: _MessageContainer["ActivityQuestCrewChanges"]
    shoot_data: _MessageContainer["ActivityShootData"]
    bingo_data: _MessageContainer["ActivityBingoData"]
    snowball_data: _MessageContainer["ActivitySnowballValueChanges"]
    choose_group_up_data: _MessageContainer["ActivityChooseGroupData"]
    mmo_data: _MessageContainer["ActivityMMODataChanges"]
    activity_buff: "AccountActivityUpdate.ActivityBuffDataArrayDirty"
    work_shop_data: _MessageContainer["ActivityMajWorkshopChanges"]
    chest_shop_discount_data: _MessageContainer["ChestShopDiscountActivityData"]

    class ActivityBuffDataArrayDirty(_Message):
        dirty: bool
        value: _MessageContainer["ActivityBuffData"]

class AccountCacheView(_Message):
    cache_version: int
    account_id: int
    nickname: str
    login_time: int
    logout_time: int
    is_online: bool
    room_id: int
    title: int
    avatar_id: int
    vip: int
    level: "AccountLevel"
    playing_game: "AccountPlayingGame"
    level3: "AccountLevel"
    avatar_frame: int
    verified: int
    ban_deadline: int
    comment_ban: int
    ban_state: int
    peak_mr_list: _MessageContainer["PeakMrItem"]
    rank_display_preference: int

class AccountCharacterSnapshot(_Message):
    created_characters: _ScalarContainer[int]
    removed_characters: _MessageContainer["Character"]
    modified_characters: _MessageContainer["Character"]
    main_character: "AccountCharacterSnapshot.MainCharacterSnapshot"
    skins: "AccountCharacterSnapshot.SkinsSnapshot"
    hidden_characters: "AccountCharacterSnapshot.HiddenCharacter"

    class MainCharacterSnapshot(_Message):
        character_id: int

    class SkinsSnapshot(_Message):
        skin_list: _ScalarContainer[int]

    class HiddenCharacter(_Message):
        hidden_list: _ScalarContainer[int]

class AccountDetailStatistic(_Message):
    game_mode: _MessageContainer["AccountStatisticByGameMode"]
    fan: _MessageContainer["AccountStatisticByFan"]
    liujumanguan: int
    fan_achieved: _MessageContainer["AccountFanAchieved"]

class AccountDetailStatisticByCategory(_Message):
    category: int
    detail_statistic: "AccountDetailStatistic"

class AccountDetailStatisticV2(_Message):
    friend_room_statistic: "AccountDetailStatistic"
    rank_statistic: "AccountDetailStatisticV2.RankStatistic"
    customized_contest_statistic: "AccountDetailStatisticV2.CustomizedContestStatistic"
    leisure_match_statistic: "AccountDetailStatistic"
    challenge_match_statistic: "AccountDetailStatisticV2.ChallengeStatistic"
    activity_match_statistic: "AccountDetailStatistic"
    ab_match_statistic: "AccountDetailStatistic"

    class RankStatistic(_Message):
        total_statistic: "AccountDetailStatisticV2.RankStatistic.RankData"
        month_statistic: "AccountDetailStatisticV2.RankStatistic.RankData"
        month_refresh_time: int

        class RankData(_Message):
            all_level_statistic: "AccountDetailStatistic"
            level_data_list: _MessageContainer["AccountDetailStatisticV2.RankStatistic.RankData.RankLevelData"]

            class RankLevelData(_Message):
                rank_level: int
                statistic: "AccountDetailStatistic"

    class CustomizedContestStatistic(_Message):
        total_statistic: "AccountDetailStatistic"
        month_statistic: "AccountDetailStatistic"
        month_refresh_time: int

    class ChallengeStatistic(_Message):
        all_season: "AccountDetailStatistic"
        season_data_list: _MessageContainer["AccountDetailStatisticV2.ChallengeStatistic.SeasonData"]

        class SeasonData(_Message):
            season_id: int
            statistic: "AccountDetailStatistic"

class AccountFanAchieved(_Message):
    mahjong_category: int
    fan: _MessageContainer["AccountStatisticByFan"]
    liujumanguan: int

class AccountGiftCodeRecord(_Message):
    used_gift_code: _ScalarContainer[str]

class AccountLevel(_Message):
    id: int
    score: int

class AccountMahjongStatistic(_Message):
    final_position_counts: _ScalarContainer[int]
    recent_round: "AccountMahjongStatistic.RoundSummary"
    recent_hu: "AccountMahjongStatistic.HuSummary"
    highest_hu: "HighestHuRecord"
    recent_20_hu_summary: "AccountMahjongStatistic.Liqi20Summary"
    recent_10_hu_summary: "AccountMahjongStatistic.LiQi10Summary"
    recent_10_game_result: _MessageContainer["AccountMahjongStatistic.GameResult"]

    class RoundSummary(_Message):
        total_count: int
        rong_count: int
        zimo_count: int
        fangchong_count: int

    class HuSummary(_Message):
        total_count: int
        dora_round_count: int
        total_fan: int

    class Liqi20Summary(_Message):
        total_count: int
        total_lidora_count: int
        average_hu_point: int

    class LiQi10Summary(_Message):
        total_xuanshang: int
        total_fanshu: int

    class GameResult(_Message):
        rank: int
        final_point: int

class AccountMailRecord(_Message):
    created_mails: _ScalarContainer[int]
    removed_mails: _MessageContainer["AccountMailRecord.MailSnapshot"]
    modified_mails: _MessageContainer["AccountMailRecord.MailSnapshot"]

    class MailSnapshot(_Message):
        mail_id: int
        reference_id: int
        create_time: int
        expire_time: int
        take_attachment: int
        attachments: _MessageContainer["RewardSlot"]

class AccountMiscSnapshot(_Message):
    faith_data: "FaithData"
    vip_reward_gained: "AccountMiscSnapshot.AccountVIPRewardSnapshot"
    vip: "AccountMiscSnapshot.AccountVIP"
    shop_info: "ShopInfo"
    month_ticket: "AccountMiscSnapshot.AccountMonthTicketSnapshot"
    recharged: "AccountMiscSnapshot.AccountRechargeInfo"
    month_ticket_v2: "AccountMiscSnapshot.AccountMonthTicketSnapshotV2"

    class AccountVIPRewardSnapshot(_Message):
        rewarded: _ScalarContainer[int]

    class MonthTicketInfo(_Message):
        id: int
        end_time: int
        last_pay_time: int
        record_start_time: int
        history: _ScalarContainer[int]

    class AccountMonthTicketSnapshot(_Message):
        tickets: _MessageContainer["AccountMiscSnapshot.MonthTicketInfo"]

    class AccountVIP(_Message):
        vip: int

    class AccountRechargeInfo(_Message):
        records: _MessageContainer["AccountMiscSnapshot.AccountRechargeInfo.RechargeRecord"]
        has_data: int

        class RechargeRecord(_Message):
            level: int
            recharge_time: int

    class AccountMonthTicketSnapshotV2(_Message):
        end_time: int
        last_pay_time: int
        record_start_time: int
        history: _ScalarContainer[int]

class AccountOwnerData(_Message):
    unlock_characters: _ScalarContainer[int]

class AccountPlayingGame(_Message):
    game_uuid: str
    category: int
    meta: "GameMetaData"

class AccountResourceSnapshot(_Message):
    bag_item: _MessageContainer["AccountResourceSnapshot.BagItemSnapshot"]
    currency: _MessageContainer["AccountResourceSnapshot.CurrencySnapshot"]
    title: "AccountResourceSnapshot.TitleSnapshot"
    used_title: "AccountResourceSnapshot.UsedTitleSnapshot"
    currency_convert: int

    class BagItemSnapshot(_Message):
        resource_id: int
        resource_count: int
        resource_version: int

    class CurrencySnapshot(_Message):
        currency_id: int
        currency_count: int

    class TitleSnapshot(_Message):
        title_list: _ScalarContainer[int]

    class UsedTitleSnapshot(_Message):
        title_id: int

class AccountSetting(_Message):
    key: int
    value: int

class AccountShiLian(_Message):
    step: int
    state: int

class AccountStatisticByFan(_Message):
    fan_id: int
    sum: int

class AccountStatisticByGameMode(_Message):
    mode: int
    game_count_sum: int
    game_final_position: _ScalarContainer[int]
    fly_count: int
    gold_earn_sum: float
    round_count_sum: int
    dadian_sum: float
    round_end: _MessageContainer["AccountStatisticByGameMode.RoundEndData"]
    ming_count_sum: int
    liqi_count_sum: int
    xun_count_sum: int
    highest_lianzhuang: int
    score_earn_sum: int
    rank_score: _MessageContainer["AccountStatisticByGameMode.RankScore"]

    class RoundEndData(_Message):
        type: int
        sum: int

    class RankScore(_Message):
        rank: int
        score_sum: int
        count: int

class AccountStatisticData(_Message):
    mahjong_category: int
    game_category: int
    statistic: "AccountMahjongStatistic"
    game_type: int

class AccountUpdate(_Message):
    numerical: _MessageContainer["AccountUpdate.NumericalUpdate"]
    character: "AccountUpdate.CharacterUpdate"
    bag: "BagUpdate"
    achievement: "AccountUpdate.AchievementUpdate"
    shilian: "AccountShiLian"
    daily_task: "AccountUpdate.DailyTaskUpdate"
    title: "AccountUpdate.TitleUpdate"
    new_recharged_list: _ScalarContainer[int]
    activity_task: "AccountUpdate.TaskUpdate"
    activity_flip_task: "AccountUpdate.TaskUpdate"
    activity_period_task: "AccountUpdate.TaskUpdate"
    activity_random_task: "AccountUpdate.TaskUpdate"
    challenge: "AccountUpdate.AccountChallengeUpdate"
    ab_match: "AccountUpdate.AccountABMatchUpdate"
    activity: "AccountActivityUpdate"
    activity_segment_task: "AccountUpdate.SegmentTaskUpdate"
    month_ticket: "AccountUpdate.MonthTicketUpdate"
    main_character: "AccountUpdate.MainCharacterUpdate"
    badge: "AccountUpdate.BadgeUpdate"

    class NumericalUpdate(_Message):
        id: int
        final: int

    class CharacterUpdate(_Message):
        characters: _MessageContainer["Character"]
        skins: _ScalarContainer[int]
        finished_endings: _ScalarContainer[int]
        rewarded_endings: _ScalarContainer[int]

    class AchievementUpdate(_Message):
        progresses: _MessageContainer["AchievementProgress"]
        rewarded_group: _ScalarContainer[int]

    class DailyTaskUpdate(_Message):
        progresses: _MessageContainer["TaskProgress"]
        task_list: _ScalarContainer[int]

    class TitleUpdate(_Message):
        new_titles: _ScalarContainer[int]
        remove_titles: _ScalarContainer[int]

    class TaskUpdate(_Message):
        progresses: _MessageContainer["TaskProgress"]
        task_list: _ScalarContainer[int]

    class AccountChallengeUpdate(_Message):
        progresses: _MessageContainer["TaskProgress"]
        level: int
        refresh_count: int
        match_count: int
        ticket_id: int
        task_list: _ScalarContainer[int]
        rewarded_season: _ScalarContainer[int]

    class AccountABMatchUpdate(_Message):
        match_id: int
        match_count: int
        buy_in_count: int
        point: int
        rewarded: bool
        match_max_point: _MessageContainer["AccountUpdate.AccountABMatchUpdate.MatchPoint"]
        quit: bool

        class MatchPoint(_Message):
            match_id: int
            point: int

    class SegmentTaskUpdate(_Message):
        progresses: _MessageContainer["SegmentTaskProgress"]
        task_list: _ScalarContainer[int]

    class MonthTicketUpdate(_Message):
        end_time: int
        last_pay_time: int

    class MainCharacterUpdate(_Message):
        character_id: int
        skin_id: int

    class BadgeUpdate(_Message):
        progresses: _MessageContainer["BadgeAchieveProgress"]

class AccSn(_Message):
    resource: "AccountResourceSnapshot"
    character: "AccountCharacterSnapshot"
    mail: "AccountMailRecord"
    achievement: "AccountAchievementSnapshot"
    misc: "AccountMiscSnapshot"
    gift_code: "AccountGiftCodeRecord"

class AccSnDa(_Message):
    account_id: int
    time: int
    snapshot: bytes

class AchievementProgress(_Message):
    id: int
    counter: int
    achieved: bool
    rewarded: bool
    achieved_time: int

class Activity(_Message):
    activity_id: int
    start_time: int
    end_time: int
    type: str

class ActivityAccumulatedPointData(_Message):
    activity_id: int
    point: int
    gained_reward_list: _ScalarContainer[int]

class ActivityArenaData(_Message):
    win_count: int
    lose_count: int
    activity_id: int
    enter_time: int
    daily_enter_count: int
    daily_enter_time: int
    max_win_count: int
    total_win_count: int

class ActivityBingoCardData(_Message):
    card_id: int
    achieved_pos: _ScalarContainer[int]
    rewarded_ids: _ScalarContainer[int]
    state: int
    achieved_records: _MessageContainer["ActivityBingoCardData.BingoAchievedRecord"]
    reward_records: _MessageContainer["ActivityBingoCardData.BingoRewardRecord"]

    class BingoAchievedRecord(_Message):
        pos: int
        time: int

    class BingoRewardRecord(_Message):
        id: int
        time: int

class ActivityBingoData(_Message):
    activity_id: int
    cards: _MessageContainer["ActivityBingoCardData"]

class ActivityBuffData(_Message):
    buff_id: int
    level: int
    count: int
    update_time: int

class ActivityChooseGroupData(_Message):
    activity_id: int
    chest_id: int
    selection_id: int

class ActivityChooseUpData(_Message):
    activity_id: int
    chest_id: int
    selection: int
    is_end: int

class ActivityCombiningData(_Message):
    activity_id: int
    workbench: _MessageContainer["ActivityCombiningWorkbench"]
    orders: _MessageContainer["ActivityCombiningOrderData"]
    recycle_bin: "ActivityCombiningWorkbench"
    menu: "ActivityCombiningMenuData"
    current_order_id: int
    bonus: "ActivityCombiningData.BonusData"
    unlocked_craft: _ScalarContainer[int]
    craft_pool: _MessageContainer["ActivityCombiningPoolData"]
    order_pool: _MessageContainer["ActivityCombiningPoolData"]

    class BonusData(_Message):
        count: int
        update_time: int

class ActivityCombiningLQData(_Message):
    activity_id: int
    workbench: _MessageContainer["ActivityCombiningWorkbench"]
    orders: _MessageContainer["ActivityCombiningOrderData"]
    recycle_bin: "ActivityCombiningWorkbench"
    unlocked_craft: _ScalarContainer[int]
    daily_bonus_count: int

class ActivityCombiningMenuData(_Message):
    menu_group: int
    generated: _MessageContainer["ActivityCombiningMenuData.MenuRequire"]
    multi_generated: _MessageContainer["ActivityCombiningMenuData.MenuRequire"]

    class MenuRequire(_Message):
        level: int
        count: int

class ActivityCombiningOrderData(_Message):
    id: int
    pos: int
    unlock_day: int
    char_id: int
    finished_craft_id: _ScalarContainer[int]
    craft_id: _ScalarContainer[int]

class ActivityCombiningPoolData(_Message):
    group: int
    count: int

class ActivityCombiningWorkbench(_Message):
    craft_id: int
    pos: int

class ActivityFeedData(_Message):
    activity_id: int
    feed_count: int
    friend_receive_data: "ActivityFeedData.CountWithTimeData"
    friend_send_data: "ActivityFeedData.CountWithTimeData"
    gift_inbox: _MessageContainer["ActivityFeedData.GiftBoxData"]
    max_inbox_id: int

    class CountWithTimeData(_Message):
        count: int
        last_update_time: int

    class GiftBoxData(_Message):
        id: int
        item_id: int
        count: int
        from_account_id: int
        time: int
        received: int

class ActivityFestivalData(_Message):
    activity_id: int
    level: int
    proposal_list: _MessageContainer["FestivalProposalData"]
    event_list: _ScalarContainer[int]
    buy_record: "SignedTimeCounterData"

class ActivityFriendGiftData(_Message):
    activity_id: int
    max_inbox_id: int
    receive_data: "ActivityFriendGiftData.CountWithTimeData"
    send_data: "ActivityFriendGiftData.CountWithTimeData"
    gift_inbox: _MessageContainer["ActivityFriendGiftData.GiftBoxData"]

    class CountWithTimeData(_Message):
        count: int
        last_update_time: int
        send_friend_id: _ScalarContainer[int]

    class GiftBoxData(_Message):
        id: int
        item_id: int
        count: int
        from_account_id: int
        time: int
        received: int

class ActivityGachaData(_Message):
    activity_id: int
    gained: _MessageContainer["GachaRecord"]

class ActivityGachaUpdateData(_Message):
    activity_id: int
    gained: _MessageContainer["GachaRecord"]
    remain_count: int

class ActivityIdTimeRecord(_Message):
    id: int
    time: int

class ActivityIslandData(_Message):
    activity_id: int
    zone: int
    bags: _MessageContainer["IslandBagData"]
    zones: _MessageContainer["IslandZoneData"]

class ActivityMajClubChanges(_Message):
    game: "ActivityMajClubGameDataChanges"
    upgrade: "ActivityMajClubUpgradeDataChanges"
    illustrated_book: "ActivityMajClubIllustratedBookDataChanges"

class ActivityMajClubCharacterData(_Message):
    id: int
    tags: _ScalarContainer[int]
    power: int

class ActivityMajClubCharacterDataArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["ActivityMajClubCharacterData"]

class ActivityMajClubCharacterRoomData(_Message):
    character_id: int
    room_id: int
    desktop_id: int

class ActivityMajClubCharacterRoomDataArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["ActivityMajClubCharacterRoomData"]

class ActivityMajClubCustomerData(_Message):
    id: int
    power: int
    patience: int

class ActivityMajClubData(_Message):
    activity_id: int
    game: "ActivityMajClubGameData"
    upgrade: "ActivityMajClubUpgradeData"
    illustrated_book: "ActivityMajClubIllustratedBookData"

class ActivityMajClubGameData(_Message):
    level: int
    character_room_data: _MessageContainer["ActivityMajClubCharacterRoomData"]
    customers: _MessageContainer["ActivityMajClubCustomerData"]
    start_time: int

class ActivityMajClubGameDataChanges(_Message):
    level: "UInt32Dirty"
    character_room_data: "ActivityMajClubCharacterRoomDataArrayDirty"

class ActivityMajClubIllustratedBookData(_Message):
    unlocked_customer_level_1: _ScalarContainer[int]
    unlocked_customer_level_2: _ScalarContainer[int]
    highest_income: int
    total_customer_count: int

class ActivityMajClubIllustratedBookDataChanges(_Message):
    unlocked_customer_level_1: "UInt32ArrayDirty"
    unlocked_customer_level_2: "UInt32ArrayDirty"
    highest_income: "UInt32Dirty"
    total_customer_count: "UInt32Dirty"

class ActivityMajClubRoomData(_Message):
    id: int
    desktop_count_level: int
    desktop_fee_level: int

class ActivityMajClubRoomDataArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["ActivityMajClubRoomData"]

class ActivityMajClubUpgradeData(_Message):
    rooms: _MessageContainer["ActivityMajClubRoomData"]
    characters: _MessageContainer["ActivityMajClubCharacterData"]
    wait_zone_level: int

class ActivityMajClubUpgradeDataChanges(_Message):
    rooms: "ActivityMajClubRoomDataArrayDirty"
    characters: "ActivityMajClubCharacterDataArrayDirty"
    wait_zone_level: "UInt32Dirty"

class ActivityMajWorkshopChanges(_Message):
    game: "ActivityMajWorkshopGameDataChanges"
    illustrated_book: "ActivityMajWorkshopIllustratedBookChanges"
    activity_id: int

class ActivityMajWorkshopCraft(_Message):
    id: int
    count: int

class ActivityMajWorkshopCraftArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["ActivityMajWorkshopCraft"]

class ActivityMajWorkshopData(_Message):
    activity_id: int
    game: "ActivityMajWorkshopGameData"
    illustrated_book: "ActivityMajWorkshopIllustratedBook"

class ActivityMajWorkshopGameData(_Message):
    level: int
    sell_bouns_count: int
    crafts: _MessageContainer["ActivityMajWorkshopCraft"]
    gardens: _MessageContainer["ActivityMajWorkshopGarden"]
    orders: _MessageContainer["ActivityMajWorkshopOrder"]
    last_sell_bouns_time: int
    understood_order_ids: _ScalarContainer[int]
    selected_order_id: int

class ActivityMajWorkshopGameDataChanges(_Message):
    level: "UInt32Dirty"
    sell_bouns_count: "UInt32Dirty"
    crafts: "ActivityMajWorkshopCraftArrayDirty"
    gardens: "ActivityMajWorkshopGardenArrayDirty"
    orders: "ActivityMajWorkshopOrderArrayDirty"
    selected_order_id: "UInt32Dirty"

class ActivityMajWorkshopGarden(_Message):
    id: int
    last_collected_time: int

class ActivityMajWorkshopGardenArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["ActivityMajWorkshopGarden"]

class ActivityMajWorkshopIllustratedBook(_Message):
    unlocked_craft_id: _ScalarContainer[int]
    have_read_craft_id: _ScalarContainer[int]

class ActivityMajWorkshopIllustratedBookChanges(_Message):
    unlocked_craft_id: "UInt32ArrayDirty"
    have_read_craft_id: "UInt32ArrayDirty"

class ActivityMajWorkshopOrder(_Message):
    order_id: int
    id: int
    understood: bool

class ActivityMajWorkshopOrderArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["ActivityMajWorkshopOrder"]

class ActivityMarathonCheckData(_Message):
    round: int
    item: _ScalarContainer[int]
    tile: str
    tick: int
    point: int
    time_end: int

class ActivityMarathonData(_Message):
    activity_id: int
    highest_record: "MarathonGameRecord"
    race_data: "ActivityMarathonData.MarathonRaceData"
    history: _MessageContainer["ActivityMarathonData.MarathonRaceHistory"]

    class MarathonRaceData(_Message):
        id: str
        random_seed: int
        start_time: int

    class MarathonRaceHistory(_Message):
        race_data: "ActivityMarathonData.MarathonRaceData"
        record: "MarathonGameRecord"

class ActivityMMOData(_Message):
    activity_id: int
    character: "ActivityMMOData.ActivityMMOCharacterData"
    team: "ActivityMMOData.ActivityMMOTeamData"
    bag: "ActivityMMOData.ActivityMMOBagData"
    map: "ActivityMMOData.ActivityMMOMapData"
    support: "ActivityMMOData.ActivityMMOSupportData"

    class ActivityMMOCharacterData(_Message):
        character_id: int
        equipments: _ScalarContainer[int]

    class ActivityMMOTeamData(_Message):
        members: _MessageContainer["ActivityMMOTeamMember"]
        friend_list: _MessageContainer["MMOActivityTeamCandidateData"]
        friend_list_expire: int
        random_friends: _MessageContainer["MMOActivityTeamCandidateData"]
        daily_update_time: int
        npc_list: _MessageContainer["MMOActivityTeamCandidateData"]

    class ActivityMMOBagData(_Message):
        equipments: _MessageContainer["ActivityMMOEquipmentData"]
        total_gain_count: int
        total_fusion_count: int
        random_record: _MessageContainer["ActivityMMOData.ActivityMMOBagData.ActivityMMORandomRecord"]

        class ActivityMMORandomRecord(_Message):
            rarity: int
            count: int

    class ActivityMMOMapData(_Message):
        level: int
        random_seed: int
        won: int
        failed: int

    class ActivityMMOSupportData(_Message):
        last_receive_time: int
        most_supporter: "ActivityMMOSupportRecord"
        receive_support_count: int
        support_record: _MessageContainer["ActivityMMOSupportRecord"]

class ActivityMMODataChanges(_Message):
    activity_id: int
    character: "ActivityMMODataChanges.ActivityMMOCharacterDataChanges"
    team: "ActivityMMODataChanges.ActivityMMOTeamDataChanges"
    bag: "ActivityMMODataChanges.ActivityMMOBagDataChanges"
    map: "ActivityMMODataChanges.ActivityMMOMapDataChanges"
    support: "ActivityMMODataChanges.ActivityMMOSupportDataChanges"

    class ActivityMMOCharacterDataChanges(_Message):
        character_id: "UInt32Dirty"
        equipments: "UInt32ArrayDirty"

    class ActivityMMOTeamMemberArrayDirty(_Message):
        dirty: bool
        value: _MessageContainer["ActivityMMOTeamMember"]

    class ActivityMMOTeamDataChanges(_Message):
        members: "ActivityMMODataChanges.ActivityMMOTeamMemberArrayDirty"

    class ActivityMMOEquipmentsArrayDirty(_Message):
        dirty: bool
        value: _MessageContainer["ActivityMMOEquipmentData"]

    class ActivityMMOBagDataChanges(_Message):
        equipments: "ActivityMMODataChanges.ActivityMMOEquipmentsArrayDirty"
        total_gain_count: "UInt32Dirty"
        total_fusion_count: "UInt32Dirty"

    class ActivityMMOMapDataChanges(_Message):
        level: "UInt32Dirty"
        random_seed: "UInt32Dirty"
        won: "UInt32Dirty"
        failed: "UInt32Dirty"

    class ActivityMMOSupportDataChanges(_Message):
        last_receive_time: "UInt32Dirty"
        most_supporter: "ActivityMMOSupportRecordDirty"
        receive_support_count: "UInt32Dirty"

class ActivityMMOEquipmentData(_Message):
    id: int
    stack: int

class ActivityMMOSupportRecord(_Message):
    id: int
    count: int
    type: int
    character_id: int
    equipments: _ScalarContainer[int]

class ActivityMMOSupportRecordDirty(_Message):
    dirty: bool
    value: "ActivityMMOSupportRecord"

class ActivityMMOTeamMember(_Message):
    character_id: int
    equipments: _ScalarContainer[int]
    id: int
    type: int

class ActivityProgressRewardData(_Message):
    activity_id: int
    rewarded_progresses: _ScalarContainer[int]

class ActivityQuestCrewChanges(_Message):
    activity_id: int
    members: "ActivityQuestCrewChanges.QCMemberArrayDirty"
    quest_board: "ActivityQuestCrewChanges.QCQuestArrayDirty"
    market_board: "UInt32ArrayDirty"

    class QCMemberArrayDirty(_Message):
        dirty: bool
        value: _MessageContainer["QCMember"]

    class QCQuestArrayDirty(_Message):
        dirty: bool
        value: _MessageContainer["QCQuest"]

class ActivityQuestCrewData(_Message):
    activity_id: int
    members: _MessageContainer["QCMember"]
    quest_board: _MessageContainer["QCQuest"]
    market_board: _ScalarContainer[int]

class ActivityQuestCrewEffectResult(_Message):
    result_change: "ActivityQuestCrewEffectResult.QCQuestResultChange"
    consumed_change: _MessageContainer["ActivityQuestCrewEffectResult.QCQuestConsumeChange"]
    reward: "ActivityQuestCrewEffectResult.QCItemReward"

    class QCQuestResultChange(_Message):
        # 字段名 'from' 是 Python 关键字，无法声明为属性
        to: int

    class QCQuestConsumeChange(_Message):
        member_id: int
        # 字段名 'from' 是 Python 关键字，无法声明为属性
        to: int

    class QCItemReward(_Message):
        execute_reward: _MessageContainer["ExecuteReward"]

class ActivityRankPointData(_Message):
    leaderboard_id: int
    point: int
    gained_reward: bool
    gainable_time: int

class ActivityShootData(_Message):
    activity_id: int
    level: int
    enemies: _MessageContainer["ActivityShootEnemyInfo"]
    rewarded_ids: _ScalarContainer[int]
    ended: bool
    rewarded_records: _MessageContainer["ActivityShootRewardRecord"]

class ActivityShootEnemyInfo(_Message):
    group_id: int
    enemy_id: int
    hp: int

class ActivityShootEnemyInfoDirty(_Message):
    dirty: int
    enemies: _MessageContainer["ActivityShootEnemyInfo"]

class ActivityShootRewardRecord(_Message):
    enemy_id: int
    reward_id: int
    rewarded_time: int

class ActivityShootValueChange(_Message):
    level: "ActivityShootValueChange.Uint32ValueDirty"
    enemies: "ActivityShootEnemyInfoDirty"
    rewarded_ids: "ActivityShootValueChange.RewardArrayDirty"

    class Uint32ValueDirty(_Message):
        value: int
        dirty: int

    class RewardArrayDirty(_Message):
        reward_ids: _ScalarContainer[int]
        dirty: int

class ActivitySimulationDailyContest(_Message):
    day: int
    characters: _ScalarContainer[int]
    records: _MessageContainer["ActivitySimulationGameRecord"]
    round: int

class ActivitySimulationData(_Message):
    activity_id: int
    stats: _ScalarContainer[int]
    stamina_update_time: int
    daily_contest: _MessageContainer["ActivitySimulationDailyContest"]
    train_records: _MessageContainer["ActivitySimulationTrainRecord"]

class ActivitySimulationGameRecord(_Message):
    round: int
    seats: _ScalarContainer[int]
    uuid: str
    start_time: int
    scores: _ScalarContainer[int]
    messages: _MessageContainer["ActivitySimulationGameRecordMessage"]

class ActivitySimulationGameRecordMessage(_Message):
    type: int
    args: _ScalarContainer[int]
    xun: int

class ActivitySimulationTrainRecord(_Message):
    time: int
    modify_stats: _ScalarContainer[int]
    final_stats: _ScalarContainer[int]
    type: int

class ActivitySnowballData(_Message):
    activity_id: int
    level: int
    upgrade: _MessageContainer["ActivitySnowballUpgrade"]
    rewarded_level: _ScalarContainer[int]
    finished_level: _ScalarContainer[int]
    random_seed: int
    battle_id: str
    level_finished_count: int
    player_combo: int
    reward_records: _MessageContainer["ActivityIdTimeRecord"]
    finish_records: _MessageContainer["ActivityIdTimeRecord"]

class ActivitySnowballPlayerAction(_Message):
    tick: int
    track: int

class ActivitySnowballPlayerAttackedInfo(_Message):
    target: int
    track: int
    damage: int
    critia: int

class ActivitySnowballPlayerState(_Message):
    player: int
    hp: int
    mp: int

class ActivitySnowballUpgrade(_Message):
    id: int

class ActivitySnowballUpgradeDirty(_Message):
    value: _MessageContainer["ActivitySnowballUpgrade"]
    dirty: bool

class ActivitySnowballValueChanges(_Message):
    level: "UInt32Dirty"
    upgrade: "ActivitySnowballUpgradeDirty"
    rewarded_level: "UInt32ArrayDirty"
    finished_level: "UInt32ArrayDirty"
    level_finished_count: "UInt32Dirty"
    player_combo: "UInt32Dirty"

class ActivitySpotData(_Message):
    activity_id: int
    spots: _MessageContainer["ActivitySpotData.SpotData"]

    class SpotData(_Message):
        unique_id: int
        rewarded: int
        unlocked_ending: _ScalarContainer[int]
        unlocked: int

class ActivityStoryData(_Message):
    activity_id: int
    unlocked_story: _MessageContainer["UnlockedStoryData"]

class ActivityUpgradeData(_Message):
    activity_id: int
    groups: _MessageContainer["ActivityUpgradeData.LevelGroup"]
    received_level: int

    class LevelGroup(_Message):
        group_id: int
        level: int

class ActivityVillageData(_Message):
    activity_id: int
    buildings: _MessageContainer["VillageBuildingData"]
    trip: _MessageContainer["VillageTripData"]
    tasks: _MessageContainer["VillageTaskData"]
    round: int

class Announcement(_Message):
    id: int
    title: str
    content: str
    header_image: str

class AntiAddiction(_Message):
    online_duration: int

class BadgeAchieveProgress(_Message):
    id: int
    counter: int
    achieved_counter: int
    achieved_time: int

class Bag(_Message):
    items: _MessageContainer["Item"]
    daily_gain_record: _MessageContainer["ItemGainRecords"]

class BagUpdate(_Message):
    update_items: _MessageContainer["Item"]
    update_daily_gain_record: _MessageContainer["ItemGainRecords"]

class BannerActivityData(_Message):
    activity_id: int
    tag_img_url: str
    banner_background_url: str
    banner_button_url: str
    tag_name: str
    start_time: int
    end_time: int
    url: str
    type: int
    sort: int
    need_popout: int

class BillingGoods(_Message):
    id: str
    name: str
    desc: str
    icon: str
    resource_id: int
    resource_count: int

class BillingProduct(_Message):
    goods: "BillingGoods"
    currency_code: str
    currency_price: int
    sort_weight: int

class BillShortcut(_Message):
    id: int
    count: int
    dealPrice: int

class BuyRecord(_Message):
    id: int
    count: int

class ChangeNicknameRecord(_Message):
    # 字段名 'from' 是 Python 关键字，无法声明为属性
    to: str
    time: int

class Character(_Message):
    charid: int
    level: int
    exp: int
    views: _MessageContainer["ViewSlot"]
    skin: int
    is_upgraded: bool
    extra_emoji: _ScalarContainer[int]
    rewarded_level: _ScalarContainer[int]
    enabled_emoji: _ScalarContainer[int]

class ChestBindData(_Message):
    bind_id: int
    total_open_count: int
    face_black_count: int

class ChestData(_Message):
    chest_id: int
    total_open_count: int
    consume_count: int
    face_black_count: int

class ChestDataV2(_Message):
    chest_id: int
    total_open_count: int
    face_black_count: int
    ticket_face_black_count: int

class ChestDiscountActivityData(_Message):
    activity_id: int
    open_count: int

class ChestInfoDataV3(_Message):
    version: int
    bind_data: _MessageContainer["ChestBindData"]
    chest_new_activity: _MessageContainer["ChestNewActivityData"]
    chest_discount_activity: _MessageContainer["ChestDiscountActivityData"]

class ChestNewActivityData(_Message):
    activity_id: int
    new_records: _MessageContainer["ChestNewActivityData.ChestNewRecord"]
    open_count: int
    chest_id: int

    class ChestNewRecord(_Message):
        resource_id: int
        resource_count: int
        time: int

class ChestShopBoughtRecordData(_Message):
    group_id: int
    bought_count: int

class ChestShopDiscountActivityData(_Message):
    activity_id: int
    bought_record: _MessageContainer["ChestShopBoughtRecordData"]

class ClientDeviceInfo(_Message):
    platform: str
    hardware: str
    os: str
    os_version: str
    is_browser: bool
    software: str
    sale_platform: str
    hardware_vendor: str
    model_number: str
    screen_width: int
    screen_height: int
    user_agent: str
    screen_type: int
    device_id: str

class ClientDeviceInfoLog(_Message):
    device_info: "ClientDeviceInfo"
    login_time: int
    account_id: int

class ClientVersionInfo(_Message):
    resource: str
    package: str

class CommentItem(_Message):
    comment_id: int
    timestamp: int
    commenter: "PlayerBaseView"
    content: str
    is_banned: int

class ContestDetailRule(_Message):
    init_point: int
    fandian: int
    can_jifei: bool
    tianbian_value: int
    liqibang_value: int
    changbang_value: int
    noting_fafu_1: int
    noting_fafu_2: int
    noting_fafu_3: int
    have_liujumanguan: bool
    have_qieshangmanguan: bool
    have_biao_dora: bool
    have_gang_biao_dora: bool
    ming_dora_immediately_open: bool
    have_li_dora: bool
    have_gang_li_dora: bool
    have_sifenglianda: bool
    have_sigangsanle: bool
    have_sijializhi: bool
    have_jiuzhongjiupai: bool
    have_sanjiahele: bool
    have_toutiao: bool
    have_helelianzhuang: bool
    have_helezhongju: bool
    have_tingpailianzhuang: bool
    have_tingpaizhongju: bool
    have_yifa: bool
    have_nanruxiru: bool
    jingsuanyuandian: int
    shunweima_2: int
    shunweima_3: int
    shunweima_4: int
    bianjietishi: bool
    ai_level: int
    have_zimosun: bool
    disable_multi_yukaman: bool
    guyi_mode: int
    disable_leijiyiman: bool
    dora3_mode: int
    xuezhandaodi: int
    huansanzhang: int
    chuanma: int
    disable_double_yakuman: int
    disable_composite_yakuman: int
    enable_shiti: int
    enable_nontsumo_liqi: int
    disable_double_wind_four_fu: int
    disable_angang_guoshi: int
    enable_renhe: int
    enable_baopai_extend_settings: int
    fanfu: int

class ContestDetailRuleV2(_Message):
    game_rule: "ContestDetailRule"
    extra_rule: "ContestDetailRuleV2.ExtraRule"

    class ExtraRule(_Message):
        required_level: int
        max_game_count: int

class ContestGameMetaData(_Message):
    type_list: _MessageContainer["ContestGameMetaData.ContestTypeZoneData"]
    rank_type: int

    class ContestTypeZoneData(_Message):
        zone: int
        contest_type: int

class CustomizedContestAbstract(_Message):
    unique_id: int
    contest_id: int
    contest_name: str
    state: int
    creator_id: int
    create_time: int
    start_time: int
    finish_time: int
    open: bool
    public_notice: str
    contest_type: int

class CustomizedContestBase(_Message):
    unique_id: int
    contest_id: int
    contest_name: str
    state: int
    creator_id: int
    create_time: int
    start_time: int
    finish_time: int
    open: bool
    contest_type: int
    public_notice: str
    check_state: int
    checking_name: str
    rank_type: int
    show_team_rank: bool

class CustomizedContestDetail(_Message):
    unique_id: int
    contest_id: int
    contest_name: str
    state: int
    create_time: int
    start_time: int
    finish_time: int
    open: bool
    rank_rule: int
    game_mode: "GameMode"
    private_notice: str
    observer_switch: int
    emoji_switch: int
    contest_type: int
    disable_broadcast: int
    signup_start_time: int
    signup_end_time: int
    signup_type: int
    auto_match: int
    rank_type: int
    show_team_rank: bool
    tied_rank: int
    match_start_time: int
    match_end_time: int
    open_rank_percent: int

class CustomizedContestExtend(_Message):
    unique_id: int
    public_notice: str

class CustomizedContestGameEnd(_Message):
    players: _MessageContainer["CustomizedContestGameEnd.Item"]

    class Item(_Message):
        account_id: int
        nickname: str
        total_point: int

class CustomizedContestGamePlan(_Message):
    unique_id: int
    uuid: str
    ready_players: _ScalarContainer[int]
    account_ids: _ScalarContainer[int]
    game_start_time: int
    expired_time: int

class CustomizedContestGameStart(_Message):
    players: _MessageContainer["CustomizedContestGameStart.Item"]

    class Item(_Message):
        account_id: int
        nickname: str

class CustomizedContestPlayerReport(_Message):
    rank_rule: int
    rank: int
    point: int
    game_ranks: _ScalarContainer[int]
    total_game_count: int
    rank_percent: int

class Error(_Message):
    code: int
    u32_params: _ScalarContainer[int]
    str_params: _ScalarContainer[str]
    json_param: str
    level: int
    message: str

class ExchangeRecord(_Message):
    exchange_id: int
    count: int

class ExecuteResult(_Message):
    id: int
    count: int

class ExecuteReward(_Message):
    reward: "RewardSlot"
    replace: "RewardSlot"
    replace_count: int

class FaithData(_Message):
    faith_id: int
    total_open_count: int
    consume_count: int
    modify_count: int

class FakeRandomRecords(_Message):
    item_id: int
    special_item_id: int
    gain_count: int
    gain_history: _ScalarContainer[int]

class FavoriteHu(_Message):
    category: int
    type: int
    hu: "HighestHuRecord"
    mode: int

class FeedActivityData(_Message):
    activity_id: int
    feed_count: int
    friend_receive_data: "FeedActivityData.CountWithTimeData"
    friend_send_data: "FeedActivityData.CountWithTimeData"
    gift_inbox: _MessageContainer["FeedActivityData.GiftBoxData"]

    class CountWithTimeData(_Message):
        count: int
        last_update_time: int

    class GiftBoxData(_Message):
        id: int
        item_id: int
        count: int
        from_account_id: int
        time: int
        received: int

class FestivalProposalData(_Message):
    id: int
    proposal_id: int
    pos: int

class Friend(_Message):
    base: "PlayerBaseView"
    state: "AccountActiveState"
    remark: str

class GachaRecord(_Message):
    id: int
    count: int

class GameConfig(_Message):
    category: int
    mode: "GameMode"
    meta: "GameMetaData"

class GameConnectInfo(_Message):
    connect_token: str
    game_uuid: str
    location: str

class GameDetailRule(_Message):
    time_fixed: int
    time_add: int
    dora_count: int
    shiduan: int
    init_point: int
    fandian: int
    can_jifei: bool
    tianbian_value: int
    liqibang_value: int
    changbang_value: int
    noting_fafu_1: int
    noting_fafu_2: int
    noting_fafu_3: int
    have_liujumanguan: bool
    have_qieshangmanguan: bool
    have_biao_dora: bool
    have_gang_biao_dora: bool
    ming_dora_immediately_open: bool
    have_li_dora: bool
    have_gang_li_dora: bool
    have_sifenglianda: bool
    have_sigangsanle: bool
    have_sijializhi: bool
    have_jiuzhongjiupai: bool
    have_sanjiahele: bool
    have_toutiao: bool
    have_helelianzhuang: bool
    have_helezhongju: bool
    have_tingpailianzhuang: bool
    have_tingpaizhongju: bool
    have_yifa: bool
    have_nanruxiru: bool
    jingsuanyuandian: int
    shunweima_2: int
    shunweima_3: int
    shunweima_4: int
    bianjietishi: bool
    ai_level: int
    have_zimosun: bool
    disable_multi_yukaman: bool
    fanfu: int
    guyi_mode: int
    dora3_mode: int
    begin_open_mode: int
    jiuchao_mode: int
    muyu_mode: int
    open_hand: int
    xuezhandaodi: int
    huansanzhang: int
    chuanma: int
    reveal_discard: int
    field_spell_mode: int
    zhanxing: int
    tianming_mode: int
    disable_leijiyiman: bool
    disable_double_yakuman: int
    disable_composite_yakuman: int
    enable_shiti: int
    enable_nontsumo_liqi: int
    disable_double_wind_four_fu: int
    disable_angang_guoshi: int
    enable_renhe: int
    enable_baopai_extend_settings: int
    yongchang_mode: int
    hunzhiyiji_mode: int
    wanxiangxiuluo_mode: int
    beishuizhizhan_mode: int
    amusement_switches: _ScalarContainer[int]

class GameEndAction(_Message):
    state: int

class GameEndResult(_Message):
    players: _MessageContainer["GameEndResult.PlayerItem"]

    class PlayerItem(_Message):
        seat: int
        total_point: int
        part_point_1: int
        part_point_2: int
        grading_score: int
        gold: int
        origin_mr: int
        final_mr: int

class GameFinalSnapshot(_Message):
    uuid: str
    state: int
    category: int
    mode: "GameMode"
    meta: "GameMetaData"
    calculate_param: "GameFinalSnapshot.CalculateParam"
    create_time: int
    start_time: int
    finish_time: int
    seats: _MessageContainer["GameFinalSnapshot.GameSeat"]
    rounds: _MessageContainer["GameRoundSnapshot"]
    account_views: _MessageContainer["PlayerGameView"]
    final_players: _MessageContainer["GameFinalSnapshot.FinalPlayer"]
    afk_info: _MessageContainer["GameFinalSnapshot.AFKInfo"]
    robot_views: _MessageContainer["PlayerGameView"]

    class CalculateParam(_Message):
        init_point: int
        jingsuanyuandian: int
        rank_points: _ScalarContainer[int]

    class GameSeat(_Message):
        type: int
        account_id: int
        notify_endpoint: "NetworkEndpoint"
        client_address: str
        is_connected: bool

    class FinalPlayer(_Message):
        seat: int
        total_point: int
        part_point_1: int
        part_point_2: int
        grading_score: int
        gold: int
        origin_mr: int
        final_mr: int

    class AFKInfo(_Message):
        deal_tile_count: int
        moqie_count: int
        seat: int

class GameLiveHead(_Message):
    uuid: str
    start_time: int
    game_config: "GameConfig"
    players: _MessageContainer["PlayerGameView"]
    seat_list: _ScalarContainer[int]

class GameLiveSegment(_Message):
    actions: _MessageContainer["GameLiveUnit"]

class GameLiveSegmentUri(_Message):
    segment_id: int
    segment_uri: str

class GameLiveUnit(_Message):
    timestamp: int
    action_category: int
    action_data: bytes

class GameMetaData(_Message):
    room_id: int
    mode_id: int
    contest_uid: int
    contest_info: "ContestGameMetaData"
    peak_season_id: int
    peak_category: int
    peak_mr_list: _MessageContainer["PeakMrItem"]

class GameMode(_Message):
    mode: int
    ai: bool
    extendinfo: str
    detail_rule: "GameDetailRule"
    testing_environment: "GameTestingEnvironmentSet"
    game_setting: "GameSetting"

class GameNewRoundState(_Message):
    seat_states: _ScalarContainer[int]

class GameNoopAction(_Message):
    ...

class GameRoundHuData(_Message):
    hupai: "GameRoundHuData.HuPai"
    fans: _MessageContainer["GameRoundHuData.Fan"]
    score: int
    xun: int
    title_id: int
    fan_sum: int
    fu_sum: int
    yakuman_count: int
    biao_dora_count: int
    red_dora_count: int
    li_dora_count: int
    babei_count: int
    xuan_shang_count: int
    pai_left_count: int

    class HuPai(_Message):
        tile: str
        seat: int
        liqi: int

    class Fan(_Message):
        id: int
        count: int
        fan: int

class GameRoundPlayer(_Message):
    score: int
    rank: int
    result: "GameRoundPlayerResult"

class GameRoundPlayerFangChongInfo(_Message):
    seat: int
    tile: str
    pai_left_count: int

class GameRoundPlayerResult(_Message):
    type: int
    hands: _ScalarContainer[str]
    ming: _ScalarContainer[str]
    liqi_type: int
    is_fulu: bool
    is_liujumanguan: bool
    lian_zhuang: int
    hu: "GameRoundHuData"
    fangchongs: _MessageContainer["GameRoundPlayerFangChongInfo"]
    liqi_fangchong: bool
    liqi_failed: bool

class GameRoundSnapshot(_Message):
    ju: int
    ben: int
    players: _MessageContainer["GameRoundPlayer"]

class GameRuleSetting(_Message):
    round_type: int
    shiduan: bool
    dora_count: int
    thinking_type: int
    use_detail_rule: bool
    detail_rule_v2: "ContestDetailRuleV2"

class GameSetting(_Message):
    emoji_switch: int

class GameTestingEnvironmentSet(_Message):
    paixing: int
    left_count: int
    field_spell_var: int

class HighestHuRecord(_Message):
    fanshu: int
    doranum: int
    title: str
    hands: _ScalarContainer[str]
    ming: _ScalarContainer[str]
    hupai: str
    title_id: int

class I18nContext(_Message):
    lang: str
    context: str

class IslandBagData(_Message):
    id: int
    matrix: str
    items: _MessageContainer["IslandBagItemData"]

class IslandBagItemData(_Message):
    id: int
    pos: _ScalarContainer[int]
    rotate: int
    goods_id: int
    price: int

class IslandGoodsData(_Message):
    goods_id: int
    count: int
    update_time: int

class IslandZoneData(_Message):
    id: int
    currency_used: "SignedTimeCounterData"
    goods_records: _MessageContainer["IslandGoodsData"]

class Item(_Message):
    item_id: int
    stack: int

class ItemGainRecord(_Message):
    item_id: int
    count: int

class ItemGainRecords(_Message):
    record_time: int
    limit_source_id: int
    records: _MessageContainer["ItemGainRecord"]

class Mail(_Message):
    mail_id: int
    state: int
    take_attachment: bool
    title: str
    content: str
    attachments: _MessageContainer["RewardSlot"]
    create_time: int
    expire_time: int
    reference_id: int
    title_i18n: _MessageContainer["I18nContext"]
    content_i18n: _MessageContainer["I18nContext"]
    template_id: int

class MaintainNotice(_Message):
    maintain_time: int

class MarathonGameRecord(_Message):
    point: int
    distance: int
    used_tick: int

class MineActivityData(_Message):
    dig_point: _MessageContainer["Point"]
    map: _MessageContainer["MineReward"]
    id: int

class MineReward(_Message):
    point: "Point"
    reward_id: int
    received: bool

class MMOActivityTeamCandidateData(_Message):
    character_id: int
    equipments: _ScalarContainer[int]
    id: int

class MonthTicketInfo(_Message):
    id: int
    end_time: int
    last_pay_time: int

class NetworkEndpoint(_Message):
    family: str
    address: str
    port: int

class NicknameSetting(_Message):
    enable: int
    nicknames: _ScalarContainer[str]

class OpenResult(_Message):
    reward: "RewardSlot"
    replace: "RewardSlot"

class PaymentSetting(_Message):
    open_payment: int
    payment_info_show_type: int
    payment_info: str
    wechat: "PaymentSetting.WechatData"
    alipay: "PaymentSetting.AlipayData"

    class WechatData(_Message):
        disable_create: bool
        payment_source_platform: int
        enable_credit: bool

    class AlipayData(_Message):
        disable_create: bool
        payment_source_platform: int

class PaymentSettingV2(_Message):
    open_payment: int
    payment_platforms: _MessageContainer["PaymentSettingV2.PaymentSettingUnit"]

    class PaymentMaintain(_Message):
        start_time: int
        end_time: int
        goods_click_action: int
        goods_click_text: str
        enabled_channel: _ScalarContainer[str]
        disabled_platform: _ScalarContainer[str]

    class PaymentSettingUnit(_Message):
        platform: str
        is_show: bool
        goods_click_action: int
        goods_click_text: str
        maintain: "PaymentSettingV2.PaymentMaintain"
        enable_for_frozen_account: bool
        extra_data: str
        enabled_channel: _ScalarContainer[str]
        disabled_platform: _ScalarContainer[str]

class PeakMrItem(_Message):
    category: int
    season_id: int
    mr: int
    game_count: int
    rank: int
    account_id: int

class PlayerBaseView(_Message):
    account_id: int
    avatar_id: int
    title: int
    nickname: str
    level: "AccountLevel"
    level3: "AccountLevel"
    avatar_frame: int
    verified: int
    is_banned: int
    peak_mr_list: _MessageContainer["PeakMrItem"]
    rank_display_preference: int

class PlayerGameView(_Message):
    account_id: int
    avatar_id: int
    title: int
    nickname: str
    level: "AccountLevel"
    character: "Character"
    level3: "AccountLevel"
    avatar_frame: int
    verified: int
    views: _MessageContainer["ViewSlot"]
    team_id: int
    team_name: str
    peak_mr_list: _MessageContainer["PeakMrItem"]
    rank_display_preference: int
    peak_template_id: int

class Point(_Message):
    x: int
    y: int

class QCMember(_Message):
    member_id: int
    consumed_sta: "TimeCounterData"

class QCQuest(_Message):
    quest_id: int
    finished: int
    finished_time: int

class QuestionnaireBrief(_Message):
    id: int
    version_id: int
    effective_time_start: int
    effective_time_end: int
    rewards: _MessageContainer["QuestionnaireReward"]
    banner_title: str
    title: str
    type: int

class QuestionnaireDetail(_Message):
    id: int
    version_id: int
    effective_time_start: int
    effective_time_end: int
    rewards: _MessageContainer["QuestionnaireReward"]
    banner_title: str
    title: str
    announcement_title: str
    announcement_content: str
    final_text: str
    questions: _MessageContainer["QuestionnaireQuestion"]
    type: int

class QuestionnaireQuestion(_Message):
    id: int
    title: str
    describe: str
    type: str
    sub_type: str
    options: _MessageContainer["QuestionnaireQuestion.QuestionOption"]
    option_random_sort: bool
    require: bool
    max_choice: int
    next_question: _MessageContainer["QuestionnaireQuestion.NextQuestionData"]
    matrix_row: _ScalarContainer[str]
    option_random_sort_index: int

    class QuestionOption(_Message):
        label: str
        value: str
        allow_input: bool

    class NextQuestionData(_Message):
        target_question_id: int
        conditions: _MessageContainer["QuestionnaireQuestion.NextQuestionData.QuestionconditionWrapper"]

        class QuestionCondition(_Message):
            question_id: int
            op: str
            values: _ScalarContainer[str]

        class QuestionconditionWrapper(_Message):
            conditions: _MessageContainer["QuestionnaireQuestion.NextQuestionData.QuestionCondition"]

class QuestionnaireReward(_Message):
    resource_id: int
    count: int

class RandomCharacter(_Message):
    character_id: int
    skin_id: int

class RecordAnalysisedData(_Message):
    round_infos: _MessageContainer["RecordRoundInfo"]

class RecordBaBeiInfo(_Message):
    seat: int
    is_zi_mo: bool
    is_chong: bool
    is_bei: bool

class RecordCollectedData(_Message):
    uuid: str
    remarks: str
    start_time: int
    end_time: int

class RecordGame(_Message):
    uuid: str
    start_time: int
    end_time: int
    config: "GameConfig"
    accounts: _MessageContainer["RecordGame.AccountInfo"]
    result: "GameEndResult"
    robots: _MessageContainer["RecordGame.AccountInfo"]
    standard_rule: int

    class AccountInfo(_Message):
        account_id: int
        seat: int
        nickname: str
        avatar_id: int
        character: "Character"
        title: int
        level: "AccountLevel"
        level3: "AccountLevel"
        avatar_frame: int
        verified: int
        views: _MessageContainer["ViewSlot"]

class RecordGangInfo(_Message):
    seat: int
    type: int
    pai: str
    is_dora: bool
    xun: int

class RecordHuleInfo(_Message):
    hand: _ScalarContainer[str]
    ming: _ScalarContainer[str]
    hu_tile: str
    seat: int
    zimo: bool
    qinjia: bool
    liqi: bool
    doras: _ScalarContainer[str]
    li_doras: _ScalarContainer[str]
    yiman: bool
    count: int
    fans: _MessageContainer["RecordHuleInfo.RecordFanInfo"]
    fu: int
    point_zimo_qin: int
    point_zimo_xian: int
    title_id: int
    point_sum: int
    dadian: int
    is_jue_zhang: bool
    xun: int
    ting_type: int
    ting_mian: int

    class RecordFanInfo(_Message):
        val: int
        id: int

class RecordHulesInfo(_Message):
    seat: int
    hules: _MessageContainer["RecordHuleInfo"]

class RecordLiqiInfo(_Message):
    seat: int
    score: int
    is_w: bool
    is_zhen_ting: bool
    xun: int
    is_success: bool

class RecordListEntry(_Message):
    version: int
    uuid: str
    start_time: int
    end_time: int
    tag: int
    subtag: int
    players: _MessageContainer["RecordPlayerResult"]
    standard_rule: int

class RecordLiujuInfo(_Message):
    seat: int
    type: int

class RecordNoTileInfo(_Message):
    liujumanguan: bool
    players: _MessageContainer["RecordNoTilePlayerInfo"]

class RecordNoTilePlayerInfo(_Message):
    tingpai: bool
    hand: _ScalarContainer[str]
    tings: _MessageContainer["RecordTingPaiInfo"]
    liuman: bool

class RecordPeiPaiInfo(_Message):
    dora_count: int
    r_dora_count: int
    bei_count: int

class RecordPlayerResult(_Message):
    rank: int
    account_id: int
    nickname: str
    level: "AccountLevel"
    level3: "AccountLevel"
    seat: int
    pt: int
    point: int
    max_hu_type: int
    action_liqi: int
    action_rong: int
    action_zimo: int
    action_chong: int
    verified: int
    origin_mr: int
    final_mr: int
    origin_mr_rank: int
    peak_template_id: int
    rank_display_preference: int

class RecordRoundInfo(_Message):
    name: str
    chang: int
    ju: int
    ben: int
    scores: _ScalarContainer[int]
    liqi_infos: _MessageContainer["RecordLiqiInfo"]
    gang_infos: _MessageContainer["RecordGangInfo"]
    peipai_infos: _MessageContainer["RecordPeiPaiInfo"]
    babai_infos: _MessageContainer["RecordBaBeiInfo"]
    hules_info: "RecordHulesInfo"
    liuju_info: "RecordLiujuInfo"
    no_tile_info: "RecordNoTileInfo"
    xiuluo_hules_info: _MessageContainer["RecordHulesInfo"]

class RecordTingPaiInfo(_Message):
    tile: str
    haveyi: bool
    yiman: bool
    count: int
    fu: int
    biao_dora_count: int
    yiman_zimo: bool
    count_zimo: int
    fu_zimo: int

class ReqCommon(_Message):
    ...

class ResAccountUpdate(_Message):
    error: "Error"
    update: "AccountUpdate"

class ResCommon(_Message):
    error: "Error"

class RewardPlusResult(_Message):
    id: int
    count: int
    exchange: "RewardPlusResult.Exchange"

    class Exchange(_Message):
        id: int
        count: int
        exchange: int

class RewardSlot(_Message):
    id: int
    count: int

class RollingNotice(_Message):
    content: str
    start_time: int
    end_time: int
    repeat_interval: int
    repeat_time: _ScalarContainer[int]
    repeat_type: int

class Room(_Message):
    room_id: int
    owner_id: int
    mode: "GameMode"
    max_player_count: int
    persons: _MessageContainer["PlayerGameView"]
    ready_list: _ScalarContainer[int]
    is_playing: bool
    public_live: bool
    robot_count: int
    tournament_id: int
    seq: int
    pre_rule: str
    robots: _MessageContainer["PlayerGameView"]
    positions: _ScalarContainer[int]

class RPGActivity(_Message):
    activity_id: int
    last_show_uuid: str
    last_played_uuid: str
    current_state: "RPGState"
    last_show_state: "RPGState"
    received_rewards: _ScalarContainer[int]
    last_show_id: int

class RPGState(_Message):
    player_damaged: int
    monster_damaged: int
    monster_seq: int

class SeerBrief(_Message):
    uuid: str
    state: int
    expire_time: int
    player_scores: _MessageContainer["SeerScore"]
    create_time: int

class SeerEvent(_Message):
    record_index: int
    seer_index: int
    recommends: _MessageContainer["SeerRecommend"]

class SeerPrediction(_Message):
    action: int
    score: int

class SeerRecommend(_Message):
    seat: int
    predictions: _MessageContainer["SeerPrediction"]

class SeerReport(_Message):
    uuid: str
    events: _MessageContainer["SeerEvent"]
    rounds: _MessageContainer["SeerRound"]

class SeerRound(_Message):
    chang: int
    ju: int
    ben: int
    player_scores: _MessageContainer["SeerScore"]

class SeerScore(_Message):
    seat: int
    rating: int

class SegmentTaskProgress(_Message):
    id: int
    counter: int
    achieved: bool
    rewarded: bool
    failed: bool
    reward_count: int
    achieved_count: int

class ServerSettings(_Message):
    payment_setting: "PaymentSetting"
    payment_setting_v2: "PaymentSettingV2"
    nickname_setting: "NicknameSetting"

class ShopInfo(_Message):
    zhp: "ZHPShop"
    buy_records: _MessageContainer["BuyRecord"]
    last_refresh_time: int
    selected_package_records: _MessageContainer["ShopInfo.SelectedPackageBuyRecord"]

    class SelectedPackageBuyRecord(_Message):
        package_id: int
        buy_records: _MessageContainer["BuyRecord"]

class SignedTimeCounterData(_Message):
    count: int
    update_time: int

class SimulationActionData(_Message):
    type: int
    riichi: "SimulationActionData.ActionRiichiData"
    hule: "SimulationActionData.ActionHuleData"
    fulu: "SimulationActionData.ActionFuluData"
    discard_tile: "SimulationActionData.ActionDiscardData"
    deal_tile: "SimulationActionData.ActionDealTileData"

    class ActionRiichiData(_Message):
        seat: int

    class ActionHuleData(_Message):
        hule: _MessageContainer["SimulationActionData.ActionHuleData.HuleInfo"]

        class HuleInfo(_Message):
            fan: int
            zimo: bool
            point: int
            oya: bool
            player: int
            chong: int
            toutiao: bool

    class ActionFuluData(_Message):
        seat: int

    class ActionDiscardData(_Message):
        seat: int
        riichi: bool

    class ActionDealTileData(_Message):
        seat: int

class SimulationV2Ability(_Message):
    luk: int
    tec: int
    ins: int
    int: int
    res: int

class SimulationV2Buff(_Message):
    id: int
    round: int
    store: _ScalarContainer[int]

class SimulationV2Data(_Message):
    activity_id: int
    season: "SimulationV2SeasonData"
    highest_score: int
    upgrade: "SimulationV2Ability"
    event_pool: _ScalarContainer[int]
    season_count: int

class SimulationV2Effect(_Message):
    id: int

class SimulationV2Event(_Message):
    id: int
    selections: _MessageContainer["SimulationV2Event.SimulationV2EventSelection"]
    next_round: int

    class SimulationV2EventSelection(_Message):
        id: int
        results: _MessageContainer["SimulationV2Event.SimulationV2EventSelection.SimulationV2EventResult"]

        class SimulationV2EventResult(_Message):
            id: int
            weight: int

class SimulationV2EventHistory(_Message):
    id: int
    round: int

class SimulationV2Match(_Message):
    info: "SimulationV2MatchInfo"
    players: _MessageContainer["SimulationV2Match.SimulationV2Player"]
    history: _MessageContainer["SimulationV2MatchHistory"]
    rank: _ScalarContainer[int]
    is_match_end: bool
    actions: _MessageContainer["SimulationActionData"]
    buff_list: _MessageContainer["SimulationV2Buff"]
    is_first_round: bool
    last_event_remain: int
    effected_buff_list: _ScalarContainer[int]
    triggered_story: _ScalarContainer[int]

    class SimulationV2Player(_Message):
        id: int
        main: bool
        ting: int
        score: int
        fulu: int
        riichi: bool
        find_ting: _ScalarContainer[int]
        seat: int
        con_push_ting: int
        con_keep_ting: int
        ippatsu: bool

class SimulationV2MatchHistory(_Message):
    type: int
    remain: int
    score_modify: _ScalarContainer[int]
    round_start: "SimulationV2MatchHistory.RoundStartArgs"
    riichi: "SimulationV2MatchHistory.RiichiArgs"
    fulu: "SimulationV2MatchHistory.FuluArgs"
    hule: _MessageContainer["SimulationV2MatchHistory.HuleArgs"]
    push_ting: "SimulationV2MatchHistory.PushTingArgs"
    find_ting: "SimulationV2MatchHistory.FindTingArgs"
    liuju: "SimulationV2MatchHistory.LiujuArgs"
    story: "SimulationV2MatchHistory.StoryArgs"

    class RoundStartArgs(_Message):
        info: "SimulationV2MatchInfo"
        scores: _ScalarContainer[int]
        ting: int
        effected_buff_list: _ScalarContainer[int]

    class RiichiArgs(_Message):
        seat: int

    class FuluArgs(_Message):
        seat: int
        ting: int
        fulu: int

    class HuleArgs(_Message):
        seat: int
        zimo: bool
        chong_seat: int
        point: int
        fan: int
        score_modify: _ScalarContainer[int]

    class PushTingArgs(_Message):
        seat: int
        ting: int

    class FindTingArgs(_Message):
        seat: int
        target: int

    class LiujuArgs(_Message):
        ting: _ScalarContainer[int]

    class StoryArgs(_Message):
        story_id: int

class SimulationV2MatchInfo(_Message):
    chang: int
    ju: int
    ben: int
    gong: int
    remain: int

class SimulationV2MatchRecord(_Message):
    players: _MessageContainer["SimulationV2PlayerRecord"]
    round: int

class SimulationV2PlayerRecord(_Message):
    id: int
    main: bool
    score: int
    rank: int
    seat: int

class SimulationV2Record(_Message):
    hu_count: int
    chong_count: int
    highest_hu: int
    rank: _ScalarContainer[int]
    round_count: int

class SimulationV2SeasonData(_Message):
    round: int
    ability: "SimulationV2Ability"
    effect_list: _MessageContainer["SimulationV2Effect"]
    match: "SimulationV2Match"
    event: "SimulationV2Event"
    event_history: _MessageContainer["SimulationV2EventHistory"]
    record: "SimulationV2Record"
    total_score: int
    match_history: _MessageContainer["SimulationV2MatchRecord"]

class SnowballActivityBossAction(_Message):
    tick: int
    type: int
    track: int
    attack_info: "SnowballActivityBossAction.SnowballActivityBossAttackInfo"
    mp_consume_info: "SnowballActivityBossAction.SnowballActivityBossMPConsumeInfo"

    class SnowballActivityBossAttackInfo(_Message):
        damage: int
        is_con_attack: int

    class SnowballActivityBossMPConsumeInfo(_Message):
        mp_consume: int
        before_delay: int
        after_delay: int

class StringArrayDirty(_Message):
    dirty: bool
    value: _ScalarContainer[str]

class StringDirty(_Message):
    dirty: bool
    value: str

class TaskProgress(_Message):
    id: int
    counter: int
    achieved: bool
    rewarded: bool
    failed: bool
    rewarded_time: int

class TimeCounterData(_Message):
    count: int
    update_time: int

class TransparentData(_Message):
    method: str
    data: bytes
    session: str
    remote: "NetworkEndpoint"
    platform: str

class UInt32ArrayDirty(_Message):
    dirty: bool
    value: _ScalarContainer[int]

class UInt32Dirty(_Message):
    dirty: bool
    value: int

class UnlockedStoryData(_Message):
    story_id: int
    finished_ending: _ScalarContainer[int]
    rewarded_ending: _ScalarContainer[int]
    finish_rewarded: int
    all_finish_rewarded: int

class ViewSlot(_Message):
    slot: int
    item_id: int
    type: int
    item_id_list: _ScalarContainer[int]

class VillageBuildingData(_Message):
    id: int
    reward: _MessageContainer["VillageReward"]
    workers: _ScalarContainer[int]

class VillageReward(_Message):
    id: int
    count: int

class VillageTargetInfo(_Message):
    nickname: str
    avatar: int
    avatar_frame: int
    title: int
    verified: int

class VillageTaskData(_Message):
    id: int
    completed_count: int

class VillageTripData(_Message):
    start_round: int
    dest_id: int
    reward: _MessageContainer["VillageReward"]
    level: int
    info: "VillageTargetInfo"

class VoteData(_Message):
    activity_id: int
    vote: int
    count: int

class Wrapper(_Message):
    name: str
    data: bytes

class ZHPShop(_Message):
    goods: _ScalarContainer[int]
    buy_records: _MessageContainer["BuyRecord"]
    free_refresh: "ZHPShop.RefreshCount"
    cost_refresh: "ZHPShop.RefreshCount"

    class RefreshCount(_Message):
        count: int
        limit: int

class ActivityAmuletData(_Message):
    activity_id: int
    game: "AmuletGameData"
    version: int
    upgrade: "ActivityAmuletUpgradeData"
    illustrated_book: "ActivityAmuletIllustratedBookData"
    book_effect_id: int
    game_records: _MessageContainer["ActivityAmuletGameRecordData"]
    statistic: "ActivityAmuletStatisticData"

class ActivityAmuletEffectRecordData(_Message):
    id: int
    badge_id: int
    volume: int

class ActivityAmuletGameRecordData(_Message):
    effect_builds: _MessageContainer["ActivityAmuletEffectRecordData"]
    level: int
    highest_level_score: str
    highest_fan: str
    highest_score: str
    coin_consumed: str
    pack_count: int
    time: int
    highest_hu: "ActivityAmuletHuRecord"
    level_node: int

class ActivityAmuletHuRecord(_Message):
    point: str
    pai: str
    fan: str
    base: str
    effect_builds: _MessageContainer["ActivityAmuletEffectRecordData"]

class ActivityAmuletHuRecordDirty(_Message):
    dirty: bool
    value: "ActivityAmuletHuRecord"

class ActivityAmuletIllustratedBookData(_Message):
    effect_collection: _ScalarContainer[int]
    badge_collection: _ScalarContainer[int]
    rune_stone_collection: _ScalarContainer[int]

class ActivityAmuletMapNodeDataArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletMapNodeData"]

class ActivityAmuletStatisticData(_Message):
    highest_level: int
    highest_hu: "ActivityAmuletHuRecord"
    highest_level_score: str
    highest_fan: str
    highest_score: str
    pass_game_count: int
    round_count: int
    open_pack_count: int
    highest_coin_consumed: str
    character_statistic: _MessageContainer["CharacterStatistic"]
    highest_level_node: int

class ActivityAmuletTradeItemArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletTradeItem"]

class ActivityAmuletTradeRewardDirty(_Message):
    dirty: bool
    value: "AmuletTradeReward"

class ActivityAmuletUpgradeData(_Message):
    skill: _MessageContainer["AmuletSkillData"]

class AmuletActivityTingInfo(_Message):
    tile: str
    fan: str
    ting_tile: str

class AmuletAdvancedShopGoods(_Message):
    id: int
    type: int
    effect: "AmuletEffectCandidate"
    rune_stone: int
    sold: int
    price: int

class AmuletAdvancedShopGoodsArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletAdvancedShopGoods"]

class AmuletAdvancedShopUpgrade(_Message):
    id: int
    upgrade_id: int
    sold: int
    price: int

class AmuletAdvancedShopUpgradeArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletAdvancedShopUpgrade"]

class AmuletBadgeData(_Message):
    id: int
    uid: int
    store: _ScalarContainer[str]
    random: int

class AmuletBuffData(_Message):
    id: int
    store: _ScalarContainer[str]

class AmuletBuffDataArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletBuffData"]

class AmuletCharacterData(_Message):
    character_id: int
    max_hp: int
    hp: int

class AmuletCharacterDataChanges(_Message):
    character_id: "UInt32Dirty"
    hp: "UInt32Dirty"
    max_hp: "UInt32Dirty"

class AmuletEffectCandidate(_Message):
    id: int
    badge_id: int

class AmuletEffectCandidatesArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletEffectCandidate"]

class AmuletEffectCounterData(_Message):
    effect_id: int
    pack_candidate_count: int
    gain_count: int

class AmuletEffectCounterDataArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletEffectCounterData"]

class AmuletEffectData(_Message):
    id: int
    uid: int
    store: _ScalarContainer[str]
    badge: "AmuletBadgeData"
    volume: int
    tags: _ScalarContainer[int]

class AmuletEffectDataArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletEffectData"]

class AmuletEffectDataChanges(_Message):
    effect_list: "AmuletEffectDataArrayDirty"
    buff_list: "AmuletBuffDataArrayDirty"
    skill_buff_list: "AmuletBuffDataArrayDirty"
    shop_buff_list: "AmuletBuffDataArrayDirty"
    rune_stone_list: "AmuletRuneStoneArrayDirty"
    current_level_reward_pack: "UInt32Dirty"
    pack_candidates: "AmuletEffectCandidatesArrayDirty"
    pack_queue: "AmuletPackQueueArrayDirty"
    pack_goods_id: "UInt32Dirty"

class AmuletEffectedHookData(_Message):
    uid: int
    id: int
    result: "AmuletHookResult"
    type: int

class AmuletEnemyData(_Message):
    id: int
    max_hp: str
    hp: str
    atk: int

class AmuletEnemyDirty(_Message):
    dirty: bool
    value: "AmuletEnemyData"

class AmuletEventData(_Message):
    type: int
    effected_hooks: _MessageContainer["AmuletEffectedHookData"]
    value_changes: "AmuletValueChanges"
    result: "AmuletEventResult"
    event_hooks: _MessageContainer["AmuletEventHookData"]
    state: "AmuletStateData"

class AmuletEventHookData(_Message):
    remove_effect: _ScalarContainer[int]

class AmuletEventResult(_Message):
    deal_result: "AmuletEventResult.DealResult"
    hu_result: "AmuletEventResult.HuResult"
    game_end_result: "AmuletEventResult.GameEndResult"
    gang_result: "AmuletEventResult.GangResult"
    upgrade_result: "AmuletEventResult.UpgradeResult"
    new_game_result: "AmuletGameData"
    sell_effect_result: "AmuletEventResult.SellEffectResult"
    select_pack_result: "AmuletEventResult.SelectPackResult"
    gamble_result: "AmuletEventResult.GambleResult"
    advanced_shop_upgrade_result: "AmuletEventResult.AdvancedShopUpgradeResult"

    class DealResult(_Message):
        tile: int

    class HuResult(_Message):
        hu_final: "AmuletEventResult.HuResult.HuInfo"
        hu_base: "AmuletEventResult.HuResult.HuInfo"
        attack: str

        class HuInfo(_Message):
            tile: int
            fan_list: _MessageContainer["AmuletFan"]
            fan: str
            base: str
            point: str

    class GameEndResult(_Message):
        reason: int

    class GangResult(_Message):
        new_dora: _ScalarContainer[int]

    class UpgradeResult(_Message):
        level_coin: str

    class SellEffectResult(_Message):
        price: str

    class SelectPackResult(_Message):
        uid: int
        id: int
        merge_type: int
        merged_list: _ScalarContainer[int]
        merged_result: int
        badge: "AmuletBadgeData"

    class GambleResult(_Message):
        destroyed: int
        result_selection: int
        modify_tile_score: _MessageContainer["AmuletTileScore"]

    class AdvancedShopUpgradeResult(_Message):
        modify_tile_score: _MessageContainer["AmuletTileScore"]

class AmuletFan(_Message):
    id: int
    val: str
    count: int
    yiman: bool

class AmuletFanValue(_Message):
    id: int
    value: str

class AmuletFanValueArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletFanValue"]

class AmuletGameData(_Message):
    round: "AmuletGameRoundData"
    effect: "AmuletGameEffectData"
    game: "AmuletGameInfoData"
    shop: "AmuletShopData"
    record: "AmuletGameRecordData"
    state: "AmuletStateData"
    map: "AmuletMapData"
    character: "AmuletCharacterData"
    node_event: "AmuletNodeEventData"

class AmuletGameEffectData(_Message):
    effect_list: _MessageContainer["AmuletEffectData"]
    buff_list: _MessageContainer["AmuletBuffData"]
    skill_buff_list: _MessageContainer["AmuletBuffData"]
    shop_buff_list: _MessageContainer["AmuletBuffData"]
    rune_stone_list: _MessageContainer["AmuletRuneStoneData"]
    max_effect_volume: int
    pack_candidates: _MessageContainer["AmuletEffectCandidate"]
    pack_goods_id: int
    pack_queue: _MessageContainer["AmuletPackQueue"]
    pack_disable_skip: int

class AmuletGameInfoData(_Message):
    level: int
    coin: str
    max_effect_volume: int
    tile_score_map: _MessageContainer["AmuletTileScore"]
    book_effect_id: int
    fan_value_map: _MessageContainer["AmuletFanValue"]
    init_change_hand_count: int

class AmuletGameInfoDataChanges(_Message):
    level: "UInt32Dirty"
    coin: "StringDirty"
    max_effect_volume: "UInt32Dirty"
    tile_score_map: "AmuletTileScoreArrayDirty"
    fan_value_map: "AmuletFanValueArrayDirty"

class AmuletGameOperation(_Message):
    type: int
    gang: _MessageContainer["AmuletGameOperation.GangTiles"]
    value: int

    class GangTiles(_Message):
        tiles: _ScalarContainer[int]

class AmuletGameOperationArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletGameOperation"]

class AmuletGameRecordData(_Message):
    yiman_count: int
    level_hu_count: int
    game_hu_count: int
    effect_gain: int
    coin_consume: str
    coin_gain: str
    highest_hu: "ActivityAmuletHuRecord"
    highest_level_score: str
    highest_fan: str
    pack_count: int
    round_count: int
    effect_counter: _MessageContainer["AmuletEffectCounterData"]
    hu_tiles_id: _ScalarContainer[int]
    effect_upgrade_count: int

class AmuletGameRoundData(_Message):
    pool: _MessageContainer["AmuletTile"]
    tile_replace: _MessageContainer["AmuletTile"]
    tian_dora: _ScalarContainer[str]
    dora: _ScalarContainer[int]
    hands: _ScalarContainer[int]
    used_desktop: _ScalarContainer[int]
    ming: _MessageContainer["AmuletMingInfo"]
    locked_tile: _ScalarContainer[int]
    change_tile_count: int
    total_change_tile_count: int
    next_operation: _MessageContainer["AmuletGameOperation"]
    ting_list: _MessageContainer["AmuletActivityTingInfo"]
    locked_tile_count: int
    enemy: "AmuletEnemyData"
    mountain: _ScalarContainer[int]
    used: _ScalarContainer[int]
    desktop: _ScalarContainer[int]
    show_desktop: _ScalarContainer[int]
    after_gang: int
    berserk_tile: _ScalarContainer[int]
    delay_round: int
    desktop_remain: int
    show_desktop_tiles: _MessageContainer["AmuletShowDesktopTileData"]
    berserk_tile_pos: _ScalarContainer[int]

class AmuletGameShopGoods(_Message):
    id: int
    sold: bool
    goods_id: int
    price: int

class AmuletHookResult(_Message):
    add_effect: _MessageContainer["AmuletHookResult.AddEffectResult"]
    remove_effect: _ScalarContainer[int]
    add_buff: _ScalarContainer[int]
    remove_buff: _ScalarContainer[int]
    add_tian_dora: _ScalarContainer[str]
    add_dora: "AmuletHookResult.AddDoraResult"
    coin_modify: "AmuletHookResult.BigIntValueResult"
    tile_replace: _MessageContainer["AmuletTile"]
    add_show_tile: _ScalarContainer[int]
    modify_tile_score: _MessageContainer["AmuletTileScore"]
    calc_desktop_count: int
    modify_desktop_count: int
    modify_show_desktop_count: int
    modify_lock_tile_count: int
    modify_change_hands_count: int
    modify_change_hands_tile_count: int
    force_moqie: bool
    replace_hu: bool
    modify_target_point: str
    upgrade_level: bool
    modify_dora: _MessageContainer["AmuletHookResult.ModifyDoraResult"]
    modify_dora_max_count: int
    modify_shop_goods_count: int
    modify_shop_rare_weight: bool
    modify_shop_goods_price: bool
    modify_shop_pack_effect: _ScalarContainer[int]
    modify_effect_max_count: int
    modify_goods: _MessageContainer["AmuletGameShopGoods"]
    remove_goods: _ScalarContainer[int]
    modify_base: "AmuletHookResult.BigIntValueResult"
    modify_fan: "AmuletHookResult.BigIntValueResult"
    modify_fan_info: _MessageContainer["AmuletFan"]
    transform_effect: _MessageContainer["AmuletHookResult.TransformResult"]
    add_badge: _MessageContainer["AmuletHookResult.AddBadge"]
    remove_badge: _ScalarContainer[int]
    modify_effect_price: str
    copy_effect: _MessageContainer["AmuletHookResult.CopyEffect"]
    effect_growth: bool
    modify_tile_score_aura: str
    modify_hule_count: int
    can_gang: bool
    modify_change_hands_list: _ScalarContainer[int]
    modify_change_desktop: "AmuletHookResult.AmuletChangeDesktopResult"
    self_effect_id: int
    modify_change_coin: str
    set_tile_score: _MessageContainer["AmuletTileScore"]
    upgrade_effect: _MessageContainer["AmuletHookResult.UpgradeEffectResult"]
    modify_tile_base_score: _MessageContainer["AmuletTileScore"]
    heal: "AmuletHookResult.UInt32ValueResult"
    damage: "AmuletHookResult.UInt32ValueResult"
    modify_berserk_tile_count: int
    modify_enemy_max_hp: "AmuletHookResult.BigIntValueResult"
    add_fan_value: _MessageContainer["AmuletFanValue"]
    set_change_tile_count: int
    modify_shop_upgrade_goods_price: bool

    class AddEffectResult(_Message):
        uid: int
        id: int
        merge_type: int
        merged_list: _ScalarContainer[int]
        merged_result: int
        badge: "AmuletBadgeData"
        store: _ScalarContainer[str]
        volume: int

    class AddDoraResult(_Message):
        count: int
        list: _ScalarContainer[int]

    class BigIntValueResult(_Message):
        origin: str
        modify: str
        final: str

    class ModifyDoraResult(_Message):
        tile: str
        is_dora: bool
        is_red_dora: bool
        is_tian_dora: bool
        dora_count: int

    class TransformResult(_Message):
        uid: int
        effect_id: int
        add_result: "AmuletHookResult.AddEffectResult"

    class AddBadge(_Message):
        uid: int
        badge_id: int
        badge_uid: int

    class CopyEffect(_Message):
        uid: int
        from_uid: int

    class AmuletChangeDesktopResult(_Message):
        show_desktop_tiles: _MessageContainer["AmuletShowDesktopTileData"]
        desktop: _ScalarContainer[int]
        locked_tile_count: int
        desktop_remain: int
        locked_tile: _ScalarContainer[int]
        berserk_tile_pos: _ScalarContainer[int]

    class UpgradeEffectResult(_Message):
        uid: int
        id: int
        badge: "AmuletBadgeData"
        store: _ScalarContainer[str]
        volume: int

    class UInt32ValueResult(_Message):
        origin: int
        modify: int
        final: int

class AmuletMapData(_Message):
    level: int
    node: int
    map_nodes: _MessageContainer["AmuletMapNodeData"]
    transport_count: int

class AmuletMapDataChanges(_Message):
    level: "UInt32Dirty"
    node: "UInt32Dirty"
    map_nodes: "ActivityAmuletMapNodeDataArrayDirty"
    transport_count: "UInt32Dirty"

class AmuletMapNodeData(_Message):
    type: int
    sub_type: int
    args: _ScalarContainer[int]

class AmuletMingInfo(_Message):
    type: int
    tile_list: _ScalarContainer[int]

class AmuletMingInfoArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletMingInfo"]

class AmuletNodeEventChanges(_Message):
    advanced_shop_goods: "AmuletAdvancedShopGoodsArrayDirty"
    advanced_shop_refresh_count: "UInt32Dirty"
    advanced_shop_refresh_price: "UInt32Dirty"
    bonfire_selection: "UInt32ArrayDirty"
    gamble_id: "UInt32Dirty"
    gamble_count: "UInt32Dirty"
    gamble_price: "UInt32Dirty"
    gamble_selections: "UInt32ArrayDirty"
    trade_items: "ActivityAmuletTradeItemArrayDirty"
    trade_count: "UInt32Dirty"
    trade_reward: "ActivityAmuletTradeRewardDirty"
    advanced_shop_upgrade: "AmuletAdvancedShopUpgradeArrayDirty"

class AmuletNodeEventData(_Message):
    advanced_shop_goods: _MessageContainer["AmuletAdvancedShopGoods"]
    advanced_shop_refresh_count: int
    bonfire_selection: _ScalarContainer[int]
    gamble_id: int
    gamble_count: int
    gamble_price: int
    gamble_selections: _ScalarContainer[int]
    trade_items: _MessageContainer["AmuletTradeItem"]
    trade_count: int
    trade_reward: "AmuletTradeReward"
    advanced_shop_upgrade: _MessageContainer["AmuletAdvancedShopUpgrade"]
    advanced_shop_refresh_price: int

class AmuletPackQueue(_Message):
    pack_id: int
    sure_candidate: _ScalarContainer[int]
    count: int
    disable_skip: int
    source: int

class AmuletPackQueueArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletPackQueue"]

class AmuletRecordDataChanges(_Message):
    yiman_count: "UInt32Dirty"
    level_hu_count: "UInt32Dirty"
    game_hu_count: "UInt32Dirty"
    effect_gain: "UInt32Dirty"
    coin_consume: "StringDirty"
    coin_gain: "StringDirty"
    highest_hu: "ActivityAmuletHuRecordDirty"
    highest_level_score: "StringDirty"
    highest_fan: "StringDirty"
    pack_count: "UInt32Dirty"
    round_count: "UInt32Dirty"
    effect_counter: "AmuletEffectCounterDataArrayDirty"
    hu_tiles_id: "UInt32ArrayDirty"
    effect_upgrade_count: "UInt32Dirty"

class AmuletRoundDataChanges(_Message):
    pool: "AmuletTileArrayDirty"
    tile_replace: "AmuletTileArrayDirty"
    tian_dora: "StringArrayDirty"
    dora: "UInt32ArrayDirty"
    hands: "UInt32ArrayDirty"
    used_desktop: "UInt32ArrayDirty"
    used: "UInt32ArrayDirty"
    ming: "AmuletMingInfoArrayDirty"
    locked_tile: "UInt32ArrayDirty"
    change_tile_count: "UInt32Dirty"
    total_change_tile_count: "UInt32Dirty"
    next_operation: "AmuletGameOperationArrayDirty"
    ting_list: "AmuletTingInfoArrayDirty"
    desktop_remain: "UInt32Dirty"
    show_desktop_tiles: "AmuletShowDesktopTileDataArrayDirty"
    locked_tile_count: "UInt32Dirty"
    berserk_tile_pos: "UInt32ArrayDirty"
    enemy: "AmuletEnemyDirty"
    delay_round: "UInt32Dirty"

class AmuletRuneStoneArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletRuneStoneData"]

class AmuletRuneStoneData(_Message):
    id: int
    store: _ScalarContainer[str]

class AmuletShopData(_Message):
    goods: _MessageContainer["AmuletGameShopGoods"]
    shop_refresh_count: int
    refresh_price: int
    upgrade_goods: _MessageContainer["AmuletShopUpgradeGoods"]

class AmuletShopDataChanges(_Message):
    goods: "AmuletShopGoodsArrayDirty"
    shop_refresh_count: "UInt32Dirty"
    refresh_price: "UInt32Dirty"
    upgrade_goods: "AmuletShopUpgradeGoodsArrayDirty"

class AmuletShopGoodsArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletGameShopGoods"]

class AmuletShopUpgradeGoods(_Message):
    id: int
    upgrade_id: int
    level: int
    price: int

class AmuletShopUpgradeGoodsArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletShopUpgradeGoods"]

class AmuletShowDesktopTileData(_Message):
    id: int
    pos: int

class AmuletShowDesktopTileDataArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletShowDesktopTileData"]

class AmuletSkillData(_Message):
    id: int
    level: int

class AmuletStateData(_Message):
    current: int
    interrupt: int

class AmuletTile(_Message):
    id: int
    tile: str

class AmuletTileArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletTile"]

class AmuletTileScore(_Message):
    tile: str
    score: str

class AmuletTileScoreArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletTileScore"]

class AmuletTingInfoArrayDirty(_Message):
    dirty: bool
    value: _MessageContainer["AmuletActivityTingInfo"]

class AmuletTradeItem(_Message):
    id: int
    store: _ScalarContainer[int]

class AmuletTradeReward(_Message):
    id: int
    type: int
    rune_stone_id: int
    effect_id: int
    badge_id: int

class AmuletValueChanges(_Message):
    round: "AmuletRoundDataChanges"
    effect: "AmuletEffectDataChanges"
    game: "AmuletGameInfoDataChanges"
    shop: "AmuletShopDataChanges"
    record: "AmuletRecordDataChanges"
    state: "AmuletStateData"
    map: "AmuletMapDataChanges"
    character: "AmuletCharacterDataChanges"
    node_event: "AmuletNodeEventChanges"

class CharacterStatistic(_Message):
    character_id: int
    highest_level: int
    highest_score: str
    highest_level_node: int

class ActionAnGangAddGang(_Message):
    seat: int
    type: int
    tiles: str
    operation: "OptionalOperationList"
    doras: _ScalarContainer[str]
    zhenting: bool
    tingpais: _MessageContainer["TingPaiInfo"]
    muyu: "MuyuInfo"

class ActionBaBei(_Message):
    seat: int
    operation: "OptionalOperationList"
    doras: _ScalarContainer[str]
    zhenting: bool
    tingpais: _MessageContainer["TingPaiInfo"]
    moqie: bool
    tile_state: int
    muyu: "MuyuInfo"

class ActionChangeTile(_Message):
    in_tiles: _ScalarContainer[str]
    in_tile_states: _ScalarContainer[int]
    out_tiles: _ScalarContainer[str]
    out_tile_states: _ScalarContainer[int]
    doras: _ScalarContainer[str]
    tingpais0: _MessageContainer["TingPaiDiscardInfo"]
    tingpais1: _MessageContainer["TingPaiInfo"]
    operation: "OptionalOperationList"
    change_type: int

class ActionChiPengGang(_Message):
    seat: int
    type: int
    tiles: _ScalarContainer[str]
    froms: _ScalarContainer[int]
    liqi: "LiQiSuccess"
    operation: "OptionalOperationList"
    zhenting: bool
    tingpais: _MessageContainer["TingPaiDiscardInfo"]
    tile_states: _ScalarContainer[int]
    muyu: "MuyuInfo"
    scores: _ScalarContainer[int]
    liqibang: int
    yongchang: "YongchangInfo"
    hun_zhi_yi_ji_info: "HunZhiYiJiBuffInfo"

class ActionDealTile(_Message):
    seat: int
    tile: str
    left_tile_count: int
    operation: "OptionalOperationList"
    liqi: "LiQiSuccess"
    doras: _ScalarContainer[str]
    zhenting: bool
    tingpais: _MessageContainer["TingPaiDiscardInfo"]
    tile_state: int
    muyu: "MuyuInfo"
    tile_index: int
    hun_zhi_yi_ji_info: "HunZhiYiJiBuffInfo"

class ActionDiscardTile(_Message):
    seat: int
    tile: str
    is_liqi: bool
    operation: "OptionalOperationList"
    moqie: bool
    zhenting: bool
    tingpais: _MessageContainer["TingPaiInfo"]
    doras: _ScalarContainer[str]
    is_wliqi: bool
    tile_state: int
    muyu: "MuyuInfo"
    revealed: bool
    scores: _ScalarContainer[int]
    liqibang: int
    yongchang: "YongchangInfo"
    hun_zhi_yi_ji_info: "HunZhiYiJiBuffInfo"
    liqi_type_beishuizhizhan: int

class ActionFillAwaitingTiles(_Message):
    awaiting_tiles: _ScalarContainer[str]
    left_tile_count: int
    operation: "OptionalOperationList"
    liqi: "LiQiSuccess"

class ActionGangResult(_Message):
    gang_infos: "ChuanmaGang"

class ActionGangResultEnd(_Message):
    gang_infos: "ChuanmaGang"

class ActionHule(_Message):
    hules: _MessageContainer["HuleInfo"]
    old_scores: _ScalarContainer[int]
    delta_scores: _ScalarContainer[int]
    wait_timeout: int
    scores: _ScalarContainer[int]
    gameend: "GameEnd"
    doras: _ScalarContainer[str]
    muyu: "MuyuInfo"
    baopai: int
    hun_zhi_yi_ji_info: "HunZhiYiJiBuffInfo"

class ActionHuleXueZhanEnd(_Message):
    hules: _MessageContainer["HuInfoXueZhanMid"]
    old_scores: _ScalarContainer[int]
    delta_scores: _ScalarContainer[int]
    scores: _ScalarContainer[int]
    wait_timeout: int
    gameend: "GameEnd"
    doras: _ScalarContainer[str]
    muyu: "MuyuInfo"
    hules_history: _MessageContainer["HuleInfo"]

class ActionHuleXueZhanMid(_Message):
    hules: _MessageContainer["HuInfoXueZhanMid"]
    old_scores: _ScalarContainer[int]
    delta_scores: _ScalarContainer[int]
    scores: _ScalarContainer[int]
    doras: _ScalarContainer[str]
    muyu: "MuyuInfo"
    liqi: "LiQiSuccess"
    zhenting: bool

class ActionLiuJu(_Message):
    type: int
    gameend: "GameEnd"
    seat: int
    tiles: _ScalarContainer[str]
    liqi: "LiQiSuccess"
    allplayertiles: _ScalarContainer[str]
    muyu: "MuyuInfo"
    hules_history: _MessageContainer["HuleInfo"]

class ActionLockTile(_Message):
    seat: int
    scores: _ScalarContainer[int]
    liqibang: int
    tile: str
    operation: "OptionalOperationList"
    zhenting: bool
    tingpais: _MessageContainer["TingPaiInfo"]
    doras: _ScalarContainer[str]
    lock_state: int

class ActionMJStart(_Message):
    ...

class ActionNewCard(_Message):
    field_spell: int

class ActionNewRound(_Message):
    chang: int
    ju: int
    ben: int
    tiles: _ScalarContainer[str]
    dora: str
    scores: _ScalarContainer[int]
    operation: "OptionalOperationList"
    liqibang: int
    tingpais0: _MessageContainer["TingPaiDiscardInfo"]
    tingpais1: _MessageContainer["TingPaiInfo"]
    al: bool
    md5: str
    left_tile_count: int
    doras: _ScalarContainer[str]
    opens: _MessageContainer["NewRoundOpenedTiles"]
    muyu: "MuyuInfo"
    ju_count: int
    field_spell: int
    sha256: str
    yongchang: "YongchangInfo"
    saltSha256: str
    xia_ke_shang: "XiaKeShangInfo"

class ActionNoTile(_Message):
    liujumanguan: bool
    players: _MessageContainer["NoTilePlayerInfo"]
    scores: _MessageContainer["NoTileScoreInfo"]
    gameend: bool
    muyu: "MuyuInfo"
    hules_history: _MessageContainer["HuleInfo"]

class ActionPrototype(_Message):
    step: int
    name: str
    data: bytes

class ActionRevealTile(_Message):
    seat: int
    is_liqi: bool
    is_wliqi: bool
    moqie: bool
    scores: _ScalarContainer[int]
    liqibang: int
    operation: "OptionalOperationList"
    tingpais: _MessageContainer["TingPaiInfo"]
    tile: str
    zhenting: bool

class ActionSelectGap(_Message):
    gap_types: _ScalarContainer[int]
    tingpais0: _MessageContainer["TingPaiDiscardInfo"]
    tingpais1: _MessageContainer["TingPaiInfo"]
    operation: "OptionalOperationList"

class ActionSubmit(_Message):
    submits: _MessageContainer["SubmitInfo"]

class ActionTake(_Message):
    takes: _MessageContainer["TakeInfo"]
    tingpais0: _MessageContainer["TingPaiDiscardInfo"]
    tingpais1: _MessageContainer["TingPaiInfo"]
    operation: "OptionalOperationList"

class ActionUnveilTile(_Message):
    seat: int
    scores: _ScalarContainer[int]
    liqibang: int
    operation: "OptionalOperationList"

class ChuanmaGang(_Message):
    old_scores: _ScalarContainer[int]
    delta_scores: _ScalarContainer[int]
    scores: _ScalarContainer[int]
    gameend: "GameEnd"
    hules_history: _MessageContainer["HuleInfo"]

class FanInfo(_Message):
    name: str
    val: int
    id: int

class GameAction(_Message):
    passed: int
    type: int
    result: bytes
    user_input: "GameUserInput"
    user_event: "GameUserEvent"
    game_event: int

class GameChiPengGang(_Message):
    type: int
    index: int
    cancel_operation: bool
    timeuse: int

class GameDetailRecords(_Message):
    records: _ScalarContainer[bytes]
    version: int
    actions: _MessageContainer["GameAction"]
    bar: bytes

class GameEnd(_Message):
    scores: _ScalarContainer[int]

class GameSelfOperation(_Message):
    type: int
    index: int
    tile: str
    cancel_operation: bool
    moqie: bool
    timeuse: int
    tile_state: int
    change_tiles: _ScalarContainer[str]
    tile_states: _ScalarContainer[int]
    gap_type: int
    auto_operation: bool

class GameSnapshot(_Message):
    chang: int
    ju: int
    ben: int
    index_player: int
    left_tile_count: int
    hands: _ScalarContainer[str]
    doras: _ScalarContainer[str]
    liqibang: int
    players: _MessageContainer["GameSnapshot.PlayerSnapshot"]
    zhenting: bool

    class PlayerSnapshot(_Message):
        score: int
        liqiposition: int
        tilenum: int
        qipais: _ScalarContainer[str]
        mings: _MessageContainer["GameSnapshot.PlayerSnapshot.Fulu"]

        class Fulu(_Message):
            type: int
            tile: _ScalarContainer[str]
            # 字段名 'from' 是 Python 关键字，无法声明为属性

class GameUserEvent(_Message):
    seat: int
    type: int

class GameUserInput(_Message):
    seat: int
    type: int
    emo: int
    emo_id: int
    operation: "GameSelfOperation"
    cpg: "GameChiPengGang"
    vote: "GameVoteGameEnd"

class GameVoteGameEnd(_Message):
    yes: bool

class HuInfoXueZhanMid(_Message):
    seat: int
    hand_count: int
    hand: _ScalarContainer[str]
    ming: _ScalarContainer[str]
    hu_tile: str
    zimo: bool
    yiman: bool
    count: int
    fans: _MessageContainer["FanInfo"]
    fu: int
    title_id: int

class HuleInfo(_Message):
    hand: _ScalarContainer[str]
    ming: _ScalarContainer[str]
    hu_tile: str
    seat: int
    zimo: bool
    qinjia: bool
    liqi: bool
    doras: _ScalarContainer[str]
    li_doras: _ScalarContainer[str]
    yiman: bool
    count: int
    fans: _MessageContainer["FanInfo"]
    fu: int
    title: str
    point_rong: int
    point_zimo_qin: int
    point_zimo_xian: int
    title_id: int
    point_sum: int
    dadian: int
    baopai: int
    baopai_seats: _ScalarContainer[int]
    lines: _ScalarContainer[str]
    tianming_bonus: int
    baida_changed: _ScalarContainer[str]
    hu_tile_baiDa_changed: str
    xia_ke_shang_coefficient: int

class HunZhiYiJiBuffInfo(_Message):
    seat: int
    continue_deal_count: int
    overload: bool

class LiQiSuccess(_Message):
    seat: int
    score: int
    liqibang: int
    failed: bool
    liqi_type_beishuizhizhan: int
    xia_ke_shang: "XiaKeShangInfo"

class MuyuInfo(_Message):
    seat: int
    count: int
    count_max: int
    id: int

class NewRoundOpenedTiles(_Message):
    seat: int
    tiles: _ScalarContainer[str]
    count: _ScalarContainer[int]

class NoTilePlayerInfo(_Message):
    tingpai: bool
    hand: _ScalarContainer[str]
    tings: _MessageContainer["TingPaiInfo"]
    already_hule: bool

class NoTileScoreInfo(_Message):
    seat: int
    old_scores: _ScalarContainer[int]
    delta_scores: _ScalarContainer[int]
    hand: _ScalarContainer[str]
    ming: _ScalarContainer[str]
    doras: _ScalarContainer[str]
    score: int
    taxes: _ScalarContainer[int]
    lines: _ScalarContainer[str]

class OptionalOperation(_Message):
    type: int
    combination: _ScalarContainer[str]
    change_tiles: _ScalarContainer[str]
    change_tile_states: _ScalarContainer[int]
    gap_type: int

class OptionalOperationList(_Message):
    seat: int
    operation_list: _MessageContainer["OptionalOperation"]
    time_add: int
    time_fixed: int

class PlayerLeaving(_Message):
    seat: int

class RecordAnGangAddGang(_Message):
    seat: int
    type: int
    tiles: str
    doras: _ScalarContainer[str]
    operations: _MessageContainer["OptionalOperationList"]
    muyu: "MuyuInfo"

class RecordBaBei(_Message):
    seat: int
    doras: _ScalarContainer[str]
    operations: _MessageContainer["OptionalOperationList"]
    moqie: bool
    tile_state: int
    muyu: "MuyuInfo"

class RecordChangeTile(_Message):
    doras: _ScalarContainer[str]
    tingpai: _MessageContainer["RecordChangeTile.TingPai"]
    change_tile_infos: _MessageContainer["RecordChangeTile.ChangeTile"]
    operation: "OptionalOperationList"
    change_type: int
    operations: _MessageContainer["OptionalOperationList"]

    class TingPai(_Message):
        seat: int
        tingpais1: _MessageContainer["TingPaiInfo"]

    class ChangeTile(_Message):
        in_tiles: _ScalarContainer[str]
        in_tile_states: _ScalarContainer[int]
        out_tiles: _ScalarContainer[str]
        out_tile_states: _ScalarContainer[int]

class RecordChiPengGang(_Message):
    seat: int
    type: int
    tiles: _ScalarContainer[str]
    froms: _ScalarContainer[int]
    liqi: "LiQiSuccess"
    zhenting: _ScalarContainer[bool]
    operation: "OptionalOperationList"
    tile_states: _ScalarContainer[int]
    muyu: "MuyuInfo"
    scores: _ScalarContainer[int]
    liqibang: int
    yongchang: "YongchangInfo"
    hun_zhi_yi_ji_info: "HunZhiYiJiBuffInfo"

class RecordDealTile(_Message):
    seat: int
    tile: str
    left_tile_count: int
    liqi: "LiQiSuccess"
    doras: _ScalarContainer[str]
    zhenting: _ScalarContainer[bool]
    operation: "OptionalOperationList"
    tile_state: int
    muyu: "MuyuInfo"
    tile_index: int
    hun_zhi_yi_ji_info: "HunZhiYiJiBuffInfo"

class RecordDiscardTile(_Message):
    seat: int
    tile: str
    is_liqi: bool
    moqie: bool
    zhenting: _ScalarContainer[bool]
    tingpais: _MessageContainer["TingPaiInfo"]
    doras: _ScalarContainer[str]
    is_wliqi: bool
    operations: _MessageContainer["OptionalOperationList"]
    tile_state: int
    muyu: "MuyuInfo"
    yongchang: "YongchangInfo"
    hun_zhi_yi_ji_info: "HunZhiYiJiBuffInfo"
    liqi_type_beishuizhizhan: int

class RecordFillAwaitingTiles(_Message):
    awaiting_tiles: _ScalarContainer[str]
    left_tile_count: int
    operation: "OptionalOperationList"
    liqi: "LiQiSuccess"

class RecordGangResult(_Message):
    gang_infos: "ChuanmaGang"

class RecordGangResultEnd(_Message):
    gang_infos: "ChuanmaGang"

class RecordHule(_Message):
    hules: _MessageContainer["HuleInfo"]
    old_scores: _ScalarContainer[int]
    delta_scores: _ScalarContainer[int]
    wait_timeout: int
    scores: _ScalarContainer[int]
    gameend: "GameEnd"
    doras: _ScalarContainer[str]
    muyu: "MuyuInfo"
    baopai: int
    hun_zhi_yi_ji_info: "HunZhiYiJiBuffInfo"

class RecordHuleXueZhanEnd(_Message):
    hules: _MessageContainer["HuInfoXueZhanMid"]
    old_scores: _ScalarContainer[int]
    delta_scores: _ScalarContainer[int]
    scores: _ScalarContainer[int]
    wait_timeout: int
    gameend: "GameEnd"
    doras: _ScalarContainer[str]
    muyu: "MuyuInfo"
    hules_history: _MessageContainer["HuleInfo"]

class RecordHuleXueZhanMid(_Message):
    hules: _MessageContainer["HuInfoXueZhanMid"]
    old_scores: _ScalarContainer[int]
    delta_scores: _ScalarContainer[int]
    scores: _ScalarContainer[int]
    doras: _ScalarContainer[str]
    muyu: "MuyuInfo"
    liqi: "LiQiSuccess"
    zhenting: _ScalarContainer[bool]

class RecordLiuJu(_Message):
    type: int
    gameend: "GameEnd"
    seat: int
    tiles: _ScalarContainer[str]
    liqi: "LiQiSuccess"
    allplayertiles: _ScalarContainer[str]
    muyu: "MuyuInfo"
    hules_history: _MessageContainer["HuleInfo"]

class RecordLockTile(_Message):
    seat: int
    scores: _ScalarContainer[int]
    liqibang: int
    tile: str
    operation: _MessageContainer["OptionalOperationList"]
    zhentings: _ScalarContainer[bool]
    tingpais: _MessageContainer["TingPaiInfo"]
    doras: _ScalarContainer[str]
    lock_state: int

class RecordNewCard(_Message):
    field_spell: int

class RecordNewRound(_Message):
    chang: int
    ju: int
    ben: int
    dora: str
    scores: _ScalarContainer[int]
    liqibang: int
    tiles0: _ScalarContainer[str]
    tiles1: _ScalarContainer[str]
    tiles2: _ScalarContainer[str]
    tiles3: _ScalarContainer[str]
    tingpai: _MessageContainer["RecordNewRound.TingPai"]
    operation: "OptionalOperationList"
    md5: str
    paishan: str
    left_tile_count: int
    doras: _ScalarContainer[str]
    opens: _MessageContainer["NewRoundOpenedTiles"]
    muyu: "MuyuInfo"
    operations: _MessageContainer["OptionalOperationList"]
    ju_count: int
    field_spell: int
    sha256: str
    yongchang: "YongchangInfo"
    saltSha256: str
    salt: str
    xia_ke_shang: "XiaKeShangInfo"

    class TingPai(_Message):
        seat: int
        tingpais1: _MessageContainer["TingPaiInfo"]

class RecordNoTile(_Message):
    liujumanguan: bool
    players: _MessageContainer["NoTilePlayerInfo"]
    scores: _MessageContainer["NoTileScoreInfo"]
    gameend: bool
    muyu: "MuyuInfo"
    hules_history: _MessageContainer["HuleInfo"]

class RecordRevealTile(_Message):
    seat: int
    is_liqi: bool
    is_wliqi: bool
    moqie: bool
    scores: _ScalarContainer[int]
    liqibang: int
    operations: _MessageContainer["OptionalOperationList"]
    tingpais: _MessageContainer["TingPaiInfo"]
    tile: str
    zhenting: _ScalarContainer[bool]

class RecordSelectGap(_Message):
    gap_types: _ScalarContainer[int]
    tingpai: _MessageContainer["RecordSelectGap.TingPai"]
    operation: "OptionalOperationList"

    class TingPai(_Message):
        seat: int
        tingpais1: _MessageContainer["TingPaiInfo"]

class RecordSubmit(_Message):
    submits: _MessageContainer["SubmitInfo"]

class RecordTake(_Message):
    takes: _MessageContainer["TakeInfo"]
    tingpais0: _MessageContainer["TingPaiDiscardInfo"]
    tingpai: _MessageContainer["RecordTake.TingPai"]
    operation: "OptionalOperationList"

    class TingPai(_Message):
        seat: int
        tingpais1: _MessageContainer["TingPaiInfo"]

class RecordUnveilTile(_Message):
    seat: int
    scores: _ScalarContainer[int]
    liqibang: int
    operation: "OptionalOperationList"

class SubmitGroup(_Message):
    count: int
    tiles: _ScalarContainer[str]

class SubmitInfo(_Message):
    submit_seat: int
    groups: _MessageContainer["SubmitGroup"]

class TakeInfo(_Message):
    take_seat: int
    from_seat: int
    count: int
    tiles: _ScalarContainer[str]

class TingPaiDiscardInfo(_Message):
    tile: str
    zhenting: bool
    infos: _MessageContainer["TingPaiInfo"]

class TingPaiInfo(_Message):
    tile: str
    haveyi: bool
    yiman: bool
    count: int
    fu: int
    biao_dora_count: int
    yiman_zimo: bool
    count_zimo: int
    fu_zimo: int
    dora_count: int
    li_dora_count: int
    red_dora_count: int
    ying_count: int

class XiaKeShangInfo(_Message):
    score_coefficients: _ScalarContainer[int]

class YongchangInfo(_Message):
    seat: int
    moqie_count: int
    moqie_bonus: int
    shouqie_count: int
    shouqie_bonus: int

class GameRestore(_Message):
    snapshot: "GameSnapshot"
    actions: _MessageContainer["ActionPrototype"]
    passed_waiting_time: int
    game_state: int
    start_time: int
    last_pause_time_ms: int

class NotifyAccountLevelChange(_Message):
    origin: "AccountLevel"
    final: "AccountLevel"
    type: int

class NotifyActivityPoint(_Message):
    activity_points: _MessageContainer["NotifyActivityPoint.ActivityPoint"]

    class ActivityPoint(_Message):
        activity_id: int
        point: int

class NotifyActivityReward(_Message):
    activity_reward: _MessageContainer["NotifyActivityReward.ActivityReward"]

    class ActivityReward(_Message):
        activity_id: int
        rewards: _MessageContainer["RewardSlot"]

class NotifyEndGameVote(_Message):
    results: _MessageContainer["NotifyEndGameVote.VoteResult"]
    start_time: int
    duration_time: int

    class VoteResult(_Message):
        account_id: int
        yes: bool

class NotifyGameBroadcast(_Message):
    seat: int
    content: str

class NotifyGameEndResult(_Message):
    result: "GameEndResult"

class NotifyGameFinishReward(_Message):
    mode_id: int
    level_change: "NotifyGameFinishReward.LevelChange"
    match_chest: "NotifyGameFinishReward.MatchChest"
    main_character: "NotifyGameFinishReward.MainCharacter"
    character_gift: "NotifyGameFinishReward.CharacterGift"
    badges: _MessageContainer["BadgeAchieveProgress"]

    class LevelChange(_Message):
        origin: "AccountLevel"
        final: "AccountLevel"
        type: int

    class MatchChest(_Message):
        chest_id: int
        origin: int
        final: int
        is_graded: bool
        rewards: _MessageContainer["RewardSlot"]

    class MainCharacter(_Message):
        level: int
        exp: int
        add: int

    class CharacterGift(_Message):
        origin: int
        final: int
        add: int
        is_graded: bool

class NotifyGamePause(_Message):
    paused: bool

class NotifyGameTerminate(_Message):
    reason: str

class NotifyLeaderboardPoint(_Message):
    leaderboard_points: _MessageContainer["NotifyLeaderboardPoint.LeaderboardPoint"]

    class LeaderboardPoint(_Message):
        leaderboard_id: int
        point: int

class NotifyNewGame(_Message):
    game_uuid: str
    player_list: _ScalarContainer[str]

class NotifyObserveData(_Message):
    unit: "GameLiveUnit"

class NotifyPlayerConnectionState(_Message):
    seat: int
    state: int

class NotifyPlayerLoadGameReady(_Message):
    ready_id_list: _ScalarContainer[int]

class ReqAuthGame(_Message):
    account_id: int
    token: str
    game_uuid: str
    device: "ClientDeviceInfo"

class ReqAuthObserve(_Message):
    token: str

class ReqBroadcastInGame(_Message):
    content: str
    except_self: bool

class ReqChiPengGang(_Message):
    type: int
    index: int
    cancel_operation: bool
    timeuse: int

class ReqGMCommandInGaming(_Message):
    json_data: str

class ReqSelfOperation(_Message):
    type: int
    index: int
    tile: str
    cancel_operation: bool
    moqie: bool
    timeuse: int
    tile_state: int
    change_tiles: _ScalarContainer[str]
    tile_states: _ScalarContainer[int]
    gap_type: int
    auto_operation: bool

class ReqSyncGame(_Message):
    round_id: str
    step: int

class ReqVoteGameEnd(_Message):
    yes: bool

class ResAuthGame(_Message):
    error: "Error"
    players: _MessageContainer["PlayerGameView"]
    seat_list: _ScalarContainer[int]
    is_game_start: bool
    game_config: "GameConfig"
    ready_id_list: _ScalarContainer[int]
    robots: _MessageContainer["PlayerGameView"]

class ResEnterGame(_Message):
    error: "Error"
    is_end: bool
    step: int
    game_restore: "GameRestore"

class ResGameEndVote(_Message):
    success: bool
    vote_cd_end_time: int
    error: "Error"

class ResGamePlayerState(_Message):
    error: "Error"
    state_list: _ScalarContainer[int]

class ResStartObserve(_Message):
    head: "GameLiveHead"
    passed: "GameLiveSegment"

class ResSyncGame(_Message):
    error: "Error"
    is_end: bool
    step: int
    game_restore: "GameRestore"

class ContestSetting(_Message):
    level_limit: _MessageContainer["ContestSetting.LevelLimit"]
    game_limit: int
    system_broadcast: int

    class LevelLimit(_Message):
        type: int
        value: int
        operate: int

class ReqAccountInfo(_Message):
    account_id: int

class ReqAccountList(_Message):
    account_id_list: _ScalarContainer[int]

class ReqAccountStatisticInfo(_Message):
    account_id: int

class ReqAddCollectedGameRecord(_Message):
    uuid: str
    remarks: str
    start_time: int
    end_time: int

class ReqAddRoomRobot(_Message):
    position: int

class ReqAmuletActivityBuy(_Message):
    activity_id: int
    id: int

class ReqAmuletActivityEffectSort(_Message):
    activity_id: int
    sorted_id: _ScalarContainer[int]

class ReqAmuletActivityEndShopping(_Message):
    activity_id: int

class ReqAmuletActivityFetchBrief(_Message):
    activity_id: int

class ReqAmuletActivityFetchInfo(_Message):
    activity_id: int

class ReqAmuletActivityGameOperate(_Message):
    activity_id: int
    type: int
    tile_list: _ScalarContainer[int]

class ReqAmuletActivityGiveup(_Message):
    activity_id: int

class ReqAmuletActivityOperate(_Message):
    activity_id: int
    type: int
    args: _ScalarContainer[int]

class ReqAmuletActivityRefreshShop(_Message):
    activity_id: int

class ReqAmuletActivitySelectBookEffect(_Message):
    activity_id: int
    effect_id: int

class ReqAmuletActivitySelectFreeEffect(_Message):
    activity_id: int
    selected_id: int

class ReqAmuletActivitySelectPack(_Message):
    activity_id: int
    id: int

class ReqAmuletActivitySelectRewardPack(_Message):
    activity_id: int
    id: int

class ReqAmuletActivitySellEffect(_Message):
    activity_id: int
    id: int

class ReqAmuletActivitySetSkillLevel(_Message):
    activity_id: int
    skill: _MessageContainer["AmuletSkillData"]

class ReqAmuletActivityStartGame(_Message):
    activity_id: int

class ReqAmuletActivityUpgrade(_Message):
    activity_id: int

class ReqAmuletActivityUpgradeShopBuff(_Message):
    activity_id: int
    id: int

class ReqApplyFriend(_Message):
    target_id: int

class ReqArenaReward(_Message):
    activity_id: int

class ReqBindAccount(_Message):
    account: str
    password: str

class ReqBindEmail(_Message):
    email: str
    code: str
    password: str

class ReqBindOauth2(_Message):
    type: int
    token: str

class ReqBindPhoneNumber(_Message):
    code: str
    phone: str
    password: str
    multi_bind_version: bool

class ReqBingoActivityReceiveReward(_Message):
    activity_id: int
    rewards: _MessageContainer["ReqBingoActivityReceiveReward.BingoReward"]

    class BingoReward(_Message):
        reward_id: int
        card_id: int

class ReqBuyArenaTicket(_Message):
    activity_id: int

class ReqBuyFestivalProposal(_Message):
    activity_id: int

class ReqBuyFromChestShop(_Message):
    goods_id: int
    count: int
    price: int

class ReqBuyFromShop(_Message):
    goods_id: int
    count: int
    ver_price: _MessageContainer["ReqBuyFromShop.Item"]
    ver_goods: _MessageContainer["ReqBuyFromShop.Item"]
    package_goods: _MessageContainer["ReqBuyFromShop.Item"]

    class Item(_Message):
        id: int
        count: int

class ReqBuyFromZHP(_Message):
    goods_id: int
    count: int

class ReqBuyInABMatch(_Message):
    match_id: int

class ReqBuyShiLian(_Message):
    type: int

class ReqCancelGooglePlayOrder(_Message):
    order_id: str

class ReqCancelMatchQueue(_Message):
    match_mode: int

class ReqCancelUnifiedMatch(_Message):
    match_sid: str

class ReqChallangeLeaderboard(_Message):
    season: int

class ReqChangeAvatar(_Message):
    avatar_id: int

class ReqChangeCharacterSkin(_Message):
    character_id: int
    skin: int

class ReqChangeCharacterView(_Message):
    character_id: int
    slot: int
    item_id: int

class ReqChangeCollectedGameRecordRemarks(_Message):
    uuid: str
    remarks: str

class ReqChangeCommonView(_Message):
    slot: int
    value: int

class ReqChangeMainCharacter(_Message):
    character_id: int

class ReqCheckPrivacy(_Message):
    device_type: str
    versions: _MessageContainer["ReqCheckPrivacy.Versions"]

    class Versions(_Message):
        version: str
        type: int

class ReqChestNewActivitySelect(_Message):
    activity_id: int
    chest_id: int

class ReqClientMessage(_Message):
    timestamp: int
    message: str

class ReqCombiningRecycleCraft(_Message):
    activity_id: int
    pos: int

class ReqCommonViews(_Message):
    index: int

class ReqCompleteActivityFlipTaskBatch(_Message):
    task_list: _ScalarContainer[int]

class ReqCompleteActivityTask(_Message):
    task_id: int

class ReqCompleteActivityTaskBatch(_Message):
    task_list: _ScalarContainer[int]

class ReqCompletePeriodActivityTaskBatch(_Message):
    task_list: _ScalarContainer[int]

class ReqCompleteSegmentTaskReward(_Message):
    task_id: int
    count: int

class ReqCompleteVillageTask(_Message):
    task_id: int
    activity_id: int

class ReqComposeShard(_Message):
    item_id: int

class ReqCreateAlipayAppOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    client_version_string: str

class ReqCreateAlipayOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    alipay_trade_type: str
    return_url: str
    client_version_string: str

class ReqCreateAlipayScanOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    client_version_string: str

class ReqCreateBillingOrder(_Message):
    goods_id: int
    payment_platform: int
    client_type: int
    account_id: int
    client_version_string: str

class ReqCreateCustomizedContest(_Message):
    name: str
    open_show: int
    game_rule_setting: "GameMode"
    start_time: int
    end_time: int
    auto_match: int
    rank_rule: int
    contest_setting: "ContestSetting"
    rank_type: int

class ReqCreateDMMOrder(_Message):
    goods_id: int
    account_id: int
    client_type: int
    client_version_string: str

class ReqCreateEmailVerifyCode(_Message):
    email: str
    usage: int

class ReqCreateENAlipayOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateENJCBOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateENMasterCardOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateENPaypalOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateENVisaOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateGameObserveAuth(_Message):
    game_uuid: str

class ReqCreateGamePlan(_Message):
    unique_id: int
    account_list: _ScalarContainer[int]
    game_start_time: int
    shuffle_seats: int
    ai_level: int

class ReqCreateIAPOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    access_token: str
    debt_order_id: str
    client_version_string: str

class ReqCreateJPAuOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateJPCreditCardOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateJPDocomoOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateJPGMOOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateJPPaypalOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateJPPayPayOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateJPSoftbankOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateJPWebMoneyOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateKRAlipayOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateKRJCBOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateKRMasterCardOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateKRPaypalOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateKRVisaOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    return_url: str
    access_token: str
    client_version_string: str

class ReqCreateMyCardOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    debt_order_id: str
    client_version_string: str

class ReqCreateNickname(_Message):
    nickname: str
    advertise_str: str
    tag: str

class ReqCreatePaypalOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    debt_order_id: str
    client_version_string: str

class ReqCreatePhoneLoginBind(_Message):
    password: str

class ReqCreatePhoneVerifyCode(_Message):
    phone: str
    usage: int

class ReqCreateRoom(_Message):
    player_count: int
    mode: "GameMode"
    public_live: bool
    client_version_string: str
    pre_rule: str

class ReqCreateSeerReport(_Message):
    uuid: str

class ReqCreateSteamOrder(_Message):
    language: str
    account_id: int
    client_type: int
    goods_id: int
    steam_id: str
    debt_order_id: str
    client_version_string: str

class ReqCreateWechatAppOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    account_ip: str
    client_version_string: str

class ReqCreateWechatNativeOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    account_ip: str
    client_version_string: str

class ReqCreateXsollaOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    payment_method: int
    debt_order_id: str
    client_version_string: str
    account_ip: str

class ReqCreateYostarOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    order_type: int
    client_version_string: str

class ReqCreateYostarV4SDKOrder(_Message):
    goods_id: int
    client_type: int
    account_id: int
    order_type: int
    client_version_string: str

class ReqCurrentMatchInfo(_Message):
    mode_list: _ScalarContainer[int]

class ReqDeleteComment(_Message):
    target_id: int
    delete_list: _ScalarContainer[int]

class ReqDeleteMail(_Message):
    mail_id: int

class ReqDeliverAA32Order(_Message):
    account_id: int
    nsa_id: str
    nsa_token: str

class ReqDigMine(_Message):
    activity_id: int
    point: "Point"

class ReqDMMPreLogin(_Message):
    finish_url: str

class ReqDoActivitySignIn(_Message):
    activity_id: int

class ReqEmailLogin(_Message):
    email: str
    password: str
    reconnect: bool
    device: "ClientDeviceInfo"
    random_key: str
    client_version: str
    gen_access_token: bool
    currency_platforms: _ScalarContainer[int]

class ReqEnterArena(_Message):
    activity_id: int

class ReqEnterCustomizedContest(_Message):
    unique_id: int
    lang: str

class ReqExchangeActivityItem(_Message):
    exchange_id: int
    count: int

class ReqExchangeCurrency(_Message):
    id: int
    count: int

class ReqFastLogin(_Message):
    client_version_string: str

class ReqFeedActivityFeed(_Message):
    activity_id: int
    count: int

class ReqFetchAccountGameHuRecords(_Message):
    uuid: str
    category: int
    type: int

class ReqFetchAccountInfoExtra(_Message):
    account_id: int
    category: int
    type: int

class ReqFetchActivityFlipInfo(_Message):
    activity_id: int

class ReqFetchActivityRank(_Message):
    activity_id: int
    account_list: _ScalarContainer[int]

class ReqFetchAmuletActivityData(_Message):
    activity_id: int

class ReqFetchAnnouncement(_Message):
    lang: str
    platform: str

class ReqFetchBannerActivityData(_Message):
    activity_id_list: _ScalarContainer[int]
    lang: str

class ReqFetchBingoActivityData(_Message):
    activity_id: int

class ReqFetchCommentContent(_Message):
    target_id: int
    comment_id_list: _ScalarContainer[int]

class ReqFetchCommentList(_Message):
    target_id: int

class ReqFetchContestPlayerRank(_Message):
    unique_id: int
    limit: int
    offset: int

class ReqFetchContestTeamMember(_Message):
    unique_id: int
    team_id: int
    offset: int
    limit: int

class ReqFetchContestTeamPlayerRank(_Message):
    unique_id: int
    offset: int
    limit: int

class ReqFetchContestTeamRank(_Message):
    unique_id: int
    limit: int
    offset: int

class ReqFetchCustomizedContestAuthInfo(_Message):
    unique_id: int

class ReqFetchCustomizedContestByContestId(_Message):
    contest_id: int
    lang: str

class ReqFetchCustomizedContestGameLiveList(_Message):
    unique_id: int

class ReqFetchCustomizedContestGameRecords(_Message):
    unique_id: int
    last_index: int
    season_id: int

class ReqFetchCustomizedContestList(_Message):
    start: int
    count: int
    lang: str

class ReqFetchCustomizedContestOnlineInfo(_Message):
    unique_id: int

class ReqFetchDailySignActivityData(_Message):
    activity_id_list: _ScalarContainer[int]

class ReqFetchFriendGiftActivityData(_Message):
    activity_id: int
    account_list: _ScalarContainer[int]

class ReqFetchJPCommonCreditCardOrder(_Message):
    order_id: str
    account_id: int

class ReqFetchLastPrivacy(_Message):
    type: _ScalarContainer[int]

class ReqFetchManagerCustomizedContest(_Message):
    unique_id: int

class ReqFetchmanagerCustomizedContestList(_Message):
    lang: str

class ReqFetchOauth2(_Message):
    type: int

class ReqFetchOBToken(_Message):
    uuid: str

class ReqFetchProgressRewardActivityInfo(_Message):
    activity_id: int

class ReqFetchQuestionnaireDetail(_Message):
    id: int
    lang: str
    channel: str

class ReqFetchQuestionnaireList(_Message):
    lang: str
    channel: str

class ReqFetchRankPointLeaderboard(_Message):
    leaderboard_id: int

class ReqFetchReadyPlayerList(_Message):
    unique_id: int

class ReqFetchRollingNotice(_Message):
    lang: str

class ReqFetchRPGBattleHistory(_Message):
    activity_id: int

class ReqFetchSeerReport(_Message):
    uuid: str

class ReqFetchSimulationGameRank(_Message):
    activity_id: int
    day: int

class ReqFetchSimulationGameRecord(_Message):
    game_uuid: str
    activity_id: int

class ReqFetchVoteActivity(_Message):
    activity_id: int

class ReqFinishCombiningOrder(_Message):
    activity_id: int
    craft_pos: int
    order_pos: int

class ReqFinishedEnding(_Message):
    character_id: int
    story_id: int
    ending_id: int

class ReqForceCompleteChallengeTask(_Message):
    task_id: int

class ReqGainAccumulatedPointActivityReward(_Message):
    activity_id: int
    reward_id: int

class ReqGainMultiPointActivityReward(_Message):
    activity_id: int
    reward_id_list: _ScalarContainer[int]

class ReqGainRankPointReward(_Message):
    leaderboard_id: int
    activity_id: int

class ReqGainVipReward(_Message):
    vip_level: int

class ReqGameLiveInfo(_Message):
    game_uuid: str

class ReqGameLiveLeftSegment(_Message):
    game_uuid: str
    last_segment_id: int

class ReqGameLiveList(_Message):
    filter_id: int

class ReqGamePointRank(_Message):
    activity_id: int

class ReqGameRecord(_Message):
    game_uuid: str
    client_version_string: str

class ReqGameRecordList(_Message):
    start: int
    count: int
    type: int

class ReqGameRecordListV2(_Message):
    tag: int
    begin_time: int
    end_time: int
    ranks: _ScalarContainer[int]
    modes: _ScalarContainer[int]
    max_hu_type: int
    level_mode: _ScalarContainer[int]

class ReqGameRecordsDetail(_Message):
    uuid_list: _ScalarContainer[str]

class ReqGameRecordsDetailV2(_Message):
    uuid_list: _ScalarContainer[str]

class ReqGenerateAnnualReportToken(_Message):
    lang: str

class ReqGenerateCombiningCraft(_Message):
    activity_id: int
    bin_id: int

class ReqGetFriendVillageData(_Message):
    account_list: _ScalarContainer[int]
    activity_id: int

class ReqGMCommand(_Message):
    command: str

class ReqHandleFriendApply(_Message):
    target_id: int
    method: int

class ReqHeatBeat(_Message):
    no_operation_counter: int

class ReqIslandActivityBuy(_Message):
    activity_id: int
    items: _MessageContainer["ReqIslandActivityBuy.BuyItems"]

    class BuyItems(_Message):
        goods_id: int
        pos: _ScalarContainer[int]
        rotate: int
        bag_id: int
        price: int

class ReqIslandActivityMove(_Message):
    activity_id: int
    zone_id: int

class ReqIslandActivitySell(_Message):
    activity_id: int
    items: _MessageContainer["ReqIslandActivitySell.SellItem"]

    class SellItem(_Message):
        bag_id: int
        id: int
        price: int

class ReqIslandActivityTidyBag(_Message):
    activity_id: int
    bag_data: _MessageContainer["ReqIslandActivityTidyBag.BagData"]

    class BagData(_Message):
        bag_id: int
        items: _MessageContainer["ReqIslandActivityTidyBag.BagData.ITemData"]
        drops: _ScalarContainer[int]

        class ITemData(_Message):
            id: int
            pos: _ScalarContainer[int]
            rotate: int

class ReqIslandActivityUnlockBagGrid(_Message):
    activity_id: int
    bag_id: int
    pos: _ScalarContainer[int]

class ReqJoinCustomizedContestChatRoom(_Message):
    unique_id: int

class ReqJoinMatchQueue(_Message):
    match_mode: int
    client_version_string: str

class ReqJoinRoom(_Message):
    room_id: int
    client_version_string: str

class ReqLeaveComment(_Message):
    target_id: int
    content: str

class ReqLevelLeaderboard(_Message):
    type: int

class ReqLikeSNS(_Message):
    id: int

class ReqLogin(_Message):
    account: str
    password: str
    reconnect: bool
    device: "ClientDeviceInfo"
    random_key: str
    client_version: "ClientVersionInfo"
    gen_access_token: bool
    currency_platforms: _ScalarContainer[int]
    type: int
    version: int
    client_version_string: str
    tag: str

class ReqLoginBeat(_Message):
    contract: str

class ReqLogout(_Message):
    ...

class ReqLogReport(_Message):
    emoji: _MessageContainer["ReqLogReport.EmojiStat"]
    m: int
    d: int
    e: int
    f: int
    t: int
    g: int
    uuid: str
    x: int
    y: int
    z: int
    a: int
    c: "ClientDeviceInfo"
    v: int

    class EmojiStat(_Message):
        id: int
        count: int

class ReqMajClubActivityFetchData(_Message):
    activity_id: int

class ReqMajClubActivityFinishDay(_Message):
    activity_id: int
    customer_list: _MessageContainer["ReqMajClubActivityFinishDay.CustomerData"]
    income: int

    class CustomerData(_Message):
        id: int
        emo: int
        result: int
        payment_amount: int

class ReqMajClubActivitySaveRoomData(_Message):
    activity_id: int
    character_room_data: _MessageContainer["ActivityMajClubCharacterRoomData"]

class ReqMajClubActivityStartDay(_Message):
    activity_id: int
    character_room_data: _MessageContainer["ActivityMajClubCharacterRoomData"]

class ReqMajClubActivityUnlockDesktop(_Message):
    activity_id: int
    room_id: int

class ReqMajClubActivityUnlockRoom(_Message):
    activity_id: int
    room_id: int

class ReqMajClubActivityUpgradeCharacterPower(_Message):
    activity_id: int
    character_id: int

class ReqMajClubActivityUpgradeCharacterTag(_Message):
    activity_id: int
    character_id: int

class ReqMajClubActivityUpgradeRoomFee(_Message):
    activity_id: int
    room_id: int

class ReqMajClubActivityUpgradeWaiting(_Message):
    activity_id: int

class ReqMajWorkshopActivityCollect(_Message):
    activity_id: int
    garden_id: int

class ReqMajWorkshopActivityCraft(_Message):
    activity_id: int
    crafts: _ScalarContainer[int]

class ReqMajWorkshopActivityFetchData(_Message):
    activity_id: int

class ReqMajWorkshopActivityGardenRestore(_Message):
    activity_id: int
    garden_id: int

class ReqMajWorkshopActivityGardenRestoreAndCollect(_Message):
    activity_id: int
    garden_id: int

class ReqMajWorkshopActivityQuickCraft(_Message):
    activity_id: int
    target_craft_id: int
    garden_collects: _MessageContainer["ReqMajWorkshopActivityQuickCraft.ActivityMajWorkshopGardenCollect"]
    craft_steps: _MessageContainer["ReqMajWorkshopActivityQuickCraft.ActivityMajWorkshopCraftStep"]

    class ActivityMajWorkshopGardenCollect(_Message):
        garden_id: int
        use_free_collect: bool
        cost: int

    class CraftInput(_Message):
        craft_id: int
        # 字段名 'from' 是 Python 关键字，无法声明为属性

    class ActivityMajWorkshopCraftStep(_Message):
        input: _MessageContainer["ReqMajWorkshopActivityQuickCraft.CraftInput"]
        output_craft_id: int

class ReqMajWorkshopActivityRead(_Message):
    activity_id: int
    craft_id_list: _ScalarContainer[int]

class ReqMajWorkshopActivityRecovery(_Message):
    activity_id: int
    craft_id: int

class ReqMajWorkshopActivitySetSelectedOrder(_Message):
    activity_id: int
    id: int

class ReqMajWorkshopActivitySubmitOrder(_Message):
    activity_id: int
    order_id: int
    craft_id: int

class ReqMajWorkshopActivityUnderstandOrder(_Message):
    activity_id: int
    order_id: int

class ReqMarathonActivityFinishRace(_Message):
    activity_id: int
    race_data: _MessageContainer["ActivityMarathonCheckData"]
    record: "MarathonGameRecord"
    race_id: str

class ReqMarathonActivityStartRace(_Message):
    activity_id: int

class ReqMMOActivityDebugSetTeamCandidate(_Message):
    activity_id: int
    friend_list: _MessageContainer["MMOActivityTeamCandidateData"]
    random_friends: _MessageContainer["MMOActivityTeamCandidateData"]
    npc_list: _MessageContainer["MMOActivityTeamCandidateData"]

class ReqMMOActivityEquipFusion(_Message):
    activity_id: int
    equip_list: _ScalarContainer[int]
    target_type: int

class ReqMMOActivityFetchData(_Message):
    activity_id: int

class ReqMMOActivityFinishBattle(_Message):
    activity_id: int

class ReqMMOActivityReceiveSupportReward(_Message):
    activity_id: int

class ReqMMOActivitySetCharacter(_Message):
    activity_id: int
    character_id: int

class ReqMMOActivitySetEquip(_Message):
    activity_id: int
    equipments: _ScalarContainer[int]

class ReqMMOActivitySetTeamMember(_Message):
    activity_id: int
    members: _MessageContainer["ReqMMOActivitySetTeamMember.MMOActivityTeamMember"]

    class MMOActivityTeamMember(_Message):
        character_id: int
        id: int
        type: int

class ReqMMOActivityStartBattle(_Message):
    activity_id: int

class ReqMMOActivityUpdatehFriendList(_Message):
    activity_id: int

class ReqModifyBirthday(_Message):
    birthday: int

class ReqModifyNickname(_Message):
    nickname: str
    use_item_id: int

class ReqModifyPassword(_Message):
    new_password: str
    old_password: str
    secure_token: str

class ReqModifyRoom(_Message):
    robot_count: int

class ReqModifySignature(_Message):
    signature: str

class ReqMoveCombiningCraft(_Message):
    activity_id: int
    # 字段名 'from' 是 Python 关键字，无法声明为属性
    to: int

class ReqMultiAccountId(_Message):
    account_id_list: _ScalarContainer[int]

class ReqMutiChallengeLevel(_Message):
    account_id_list: _ScalarContainer[int]
    season: int

class ReqNextGameRecordList(_Message):
    iterator: str
    count: int

class ReqNextRoundVillage(_Message):
    activity_id: int

class ReqOauth2Auth(_Message):
    type: int
    code: str
    uid: str
    client_version_string: str

class ReqOauth2Check(_Message):
    type: int
    access_token: str

class ReqOauth2Login(_Message):
    type: int
    access_token: str
    reconnect: bool
    device: "ClientDeviceInfo"
    random_key: str
    client_version: "ClientVersionInfo"
    gen_access_token: bool
    currency_platforms: _ScalarContainer[int]
    version: int
    client_version_string: str
    tag: str

class ReqOauth2Signup(_Message):
    type: int
    access_token: str
    email: str
    advertise_str: str
    device: "ClientDeviceInfo"
    client_version: "ClientVersionInfo"
    client_version_string: str
    tag: str

class ReqOpenAllRewardItem(_Message):
    item_id: int

class ReqOpenChest(_Message):
    chest_id: int
    count: int
    use_ticket: bool
    choose_up_activity_id: int
    choose_group_activity_id: int
    chest_new_activity_id: int

class ReqOpenGacha(_Message):
    activity_id: int
    count: int

class ReqOpenidCheck(_Message):
    type: int
    token: str

class ReqOpenManualItem(_Message):
    item_id: int
    count: int
    select_id: int

class ReqOpenPreChestItem(_Message):
    item_id: int
    pool_id: int

class ReqOpenRandomRewardItem(_Message):
    item_id: int
    count: int

class ReqPayMonthTicket(_Message):
    ticket_id: int

class ReqPeakSeasonConfirm(_Message):
    season_id: int

class ReqPlatformBillingProducts(_Message):
    shelves_id: int

class ReqPrepareLogin(_Message):
    access_token: str
    type: int

class ReqProgressRewardActivityReceive(_Message):
    activity_id: int
    progresses: _ScalarContainer[int]

class ReqQuestCrewActivityFeed(_Message):
    activity_id: int
    member_id: _ScalarContainer[int]

class ReqQuestCrewActivityHire(_Message):
    activity_id: int
    member_id: int

class ReqQuestCrewActivityRefreshMarket(_Message):
    activity_id: int

class ReqQuestCrewActivityStartQuest(_Message):
    activity_id: int
    joined_members: _ScalarContainer[int]
    quest_id: int

class ReqRandomCharacter(_Message):
    enabled: bool
    pool: _MessageContainer["RandomCharacter"]

class ReqReadAnnouncement(_Message):
    announcement_id: int
    announcement_list: _ScalarContainer[int]

class ReqReadMail(_Message):
    mail_id: int

class ReqReadSNS(_Message):
    id: int

class ReqReceiveAchievementGroupReward(_Message):
    group_id: int

class ReqReceiveAchievementReward(_Message):
    achievement_id: int

class ReqReceiveActivityFlipTask(_Message):
    task_id: int

class ReqReceiveActivityFlipTaskBatch(_Message):
    task_list: _ScalarContainer[int]

class ReqReceiveActivityGift(_Message):
    activity_id: int
    id: int

class ReqReceiveActivitySpotReward(_Message):
    unique_id: int

class ReqReceiveAllActivityGift(_Message):
    activity_id: int

class ReqReceiveChallengeRankReward(_Message):
    season_id: int

class ReqReceiveCharacterRewards(_Message):
    character_id: int
    level: int

class ReqReceiveRPGReward(_Message):
    activity_id: int
    monster_seq: int

class ReqReceiveRPGRewards(_Message):
    activity_id: int

class ReqReceiveUpgradeActivityReward(_Message):
    activity_id: int

class ReqReceiveVillageBuildingReward(_Message):
    activity_id: int
    building_id: int
    rewards: _MessageContainer["RewardSlot"]

class ReqReceiveVillageTripReward(_Message):
    activity_id: int
    dest_id: int
    rewards: _MessageContainer["RewardSlot"]

class ReqRecoverCombiningRecycle(_Message):
    activity_id: int

class ReqRefreshDailyTask(_Message):
    task_id: int

class ReqRefreshGameObserveAuth(_Message):
    token: str

class ReqRemarkFriend(_Message):
    account_id: int
    remark: str

class ReqRemoveCollectedGameRecord(_Message):
    uuid: str

class ReqRemoveFriend(_Message):
    target_id: int

class ReqReplySNS(_Message):
    id: int

class ReqReshZHPShop(_Message):
    free_refresh: int
    cost_refresh: int

class ReqResolveFestivalActivityEvent(_Message):
    activity_id: int
    id: int
    select: int

class ReqResolveFestivalActivityProposal(_Message):
    activity_id: int
    id: int
    select: int

class ReqRichmanChestInfo(_Message):
    activity_id: int

class ReqRichmanNextMove(_Message):
    activity_id: int

class ReqRichmanSpecialMove(_Message):
    activity_id: int
    step: int

class ReqRoomDressing(_Message):
    dressing: bool

class ReqRoomKickPlayer(_Message):
    id: int

class ReqRoomReady(_Message):
    ready: bool

class ReqRoomStart(_Message):
    ...

class ReqSaveCommonViews(_Message):
    views: _MessageContainer["ViewSlot"]
    save_index: int
    is_use: int
    name: str

class ReqSayChatMessage(_Message):
    content: str
    unique_id: int

class ReqSearchAccountByEidLobby(_Message):
    eid: int

class ReqSearchAccountById(_Message):
    account_id: int

class ReqSearchAccountByPattern(_Message):
    search_next: bool
    pattern: str

class ReqSeasonInfo(_Message):
    season_type: int

class ReqSeasonLeaderboard(_Message):
    season_type: int
    season_id: int
    dimension: int

class ReqSelectChestChooseGroupActivity(_Message):
    activity_id: int
    selection: int
    chest_id: int

class ReqSelectChestChooseUp(_Message):
    activity_id: int
    selection: int
    chest_id: int

class ReqSellItem(_Message):
    sells: _MessageContainer["ReqSellItem.Item"]

    class Item(_Message):
        item_id: int
        count: int

class ReqSendActivityGiftToFriend(_Message):
    activity_id: int
    item_id: int
    target_id: int

class ReqSendClientMessage(_Message):
    target_id: int
    type: int
    content: str

class ReqSendGiftToCharacter(_Message):
    character_id: int
    gifts: _MessageContainer["ReqSendGiftToCharacter.Gift"]

    class Gift(_Message):
        item_id: int
        count: int

class ReqSetAccountFavoriteHu(_Message):
    mode: int
    category: int
    type: int
    uuid: str
    chang: int
    ju: int
    ben: int

class ReqSetActivityBuff(_Message):
    buff_list: _MessageContainer["ReqSetActivityBuff.BuffInfo"]
    activity_id: int

    class BuffInfo(_Message):
        buff_id: int
        level: int

class ReqSetFriendRoomRandomBotChar(_Message):
    disable_random_char: int

class ReqSetHiddenCharacter(_Message):
    chara_list: _ScalarContainer[int]

class ReqSetHiddenHandsView(_Message):
    hidden_hands_view: _ScalarContainer[int]

class ReqSetLoadingImage(_Message):
    images: _ScalarContainer[int]

class ReqSetRankDisplayPreference(_Message):
    type: int

class ReqSetVerifiedHidden(_Message):
    verified_hidden: int

class ReqSetVillageWorker(_Message):
    building_id: int
    worker_pos: int
    activity_id: int

class ReqShootActivityAttackEnemies(_Message):
    activity_id: int
    bullets_count: int
    position: int

class ReqShopPurchase(_Message):
    type: str
    id: int

class ReqSignupAccount(_Message):
    account: str
    password: str
    code: str
    type: int
    device: "ClientDeviceInfo"
    client_version_string: str
    tag: str

class ReqSignupCustomizedContest(_Message):
    unique_id: int
    client_version_string: str

class ReqSimulationActivityTrain(_Message):
    activity_id: int
    type: int

class ReqSimV2ActivityEndMatch(_Message):
    activity_id: int

class ReqSimV2ActivityFetchInfo(_Message):
    activity_id: int

class ReqSimV2ActivityGiveUp(_Message):
    activity_id: int

class ReqSimV2ActivitySelectEvent(_Message):
    activity_id: int
    selection_id: int

class ReqSimV2ActivitySetUpgrade(_Message):
    activity_id: int
    upgrade: "SimulationV2Ability"

class ReqSimV2ActivityStartMatch(_Message):
    activity_id: int

class ReqSimV2ActivityStartSeason(_Message):
    activity_id: int

class ReqSimV2ActivityTrain(_Message):
    activity_id: int
    ability: int
    skip: int

class ReqSnowballActivityFinishBattle(_Message):
    activity_id: int
    player_action: _MessageContainer["ActivitySnowballPlayerAction"]
    result: int
    battle_id: str

class ReqSnowballActivityReceiveReward(_Message):
    activity_id: int
    level: _ScalarContainer[int]

class ReqSnowballActivityStartBattle(_Message):
    activity_id: int

class ReqSnowballActivityUpgrade(_Message):
    activity_id: int
    upgrade: _MessageContainer["ActivitySnowballUpgrade"]

class ReqSolveGooglePlayOrder(_Message):
    inapp_purchase_data: str
    inapp_data_signature: str

class ReqSolveGooglePlayOrderV3(_Message):
    order_id: str
    transaction_id: str
    token: str
    account_id: int

class ReqStartCustomizedContest(_Message):
    unique_id: int
    client_version_string: str

class ReqStartSimulationActivityGame(_Message):
    activity_id: int

class ReqStartUnifiedMatch(_Message):
    match_sid: str
    client_version_string: str

class ReqStartVillageTrip(_Message):
    dest: int
    activity_id: int

class ReqStopCustomizedContest(_Message):
    unique_id: int

class ReqStoryActivityReceiveAllFinishReward(_Message):
    activity_id: int
    story_id: int

class ReqStoryActivityReceiveEndingReward(_Message):
    activity_id: int
    story_id: int
    ending_id: int

class ReqStoryActivityReceiveFinishReward(_Message):
    activity_id: int
    story_id: int

class ReqStoryActivityUnlock(_Message):
    activity_id: int
    story_id: int

class ReqStoryActivityUnlockEnding(_Message):
    activity_id: int
    story_id: int
    ending_id: int

class ReqStoryActivityUnlockEndingAndReceive(_Message):
    activity_id: int
    story_id: int
    ending_id: int

class ReqSubmitQuestionnaire(_Message):
    questionnaire_id: int
    questionnaire_version_id: int
    answers: _MessageContainer["ReqSubmitQuestionnaire.QuestionnaireAnswer"]
    open_time: int
    finish_time: int
    client: str

    class QuestionnaireAnswer(_Message):
        question_id: int
        values: _MessageContainer["ReqSubmitQuestionnaire.QuestionnaireAnswer.QuestionnaireAnswerValue"]

        class QuestionnaireAnswerValue(_Message):
            value: str
            custom_input: str

class ReqTakeAttachment(_Message):
    mail_id: int

class ReqTargetCustomizedContest(_Message):
    unique_id: int

class ReqTaskRequest(_Message):
    params: _ScalarContainer[int]

class ReqUnbindPhoneNumber(_Message):
    code: str
    phone: str
    password: str

class ReqUnlockActivitySpot(_Message):
    unique_id: int

class ReqUnlockActivitySpotEnding(_Message):
    unique_id: int
    ending_id: int

class ReqUpdateAccountSettings(_Message):
    setting: "AccountSetting"

class ReqUpdateCharacterSort(_Message):
    sort: _ScalarContainer[int]
    other_sort: _ScalarContainer[int]
    hidden_characters: _ScalarContainer[int]

class ReqUpdateClientValue(_Message):
    key: int
    value: int

class ReqUpdateCommentSetting(_Message):
    comment_allow: int

class ReqUpdateIDCardInfo(_Message):
    fullname: str
    card_no: str

class ReqUpdateManagerCustomizedContest(_Message):
    name: str
    open_show: int
    game_rule_setting: "GameMode"
    start_time: int
    end_time: int
    unique_id: int
    auto_match: int
    rank_rule: int
    contest_setting: "ContestSetting"

class ReqUpdateReadComment(_Message):
    read_id: int

class ReqUpgradeActivityBuff(_Message):
    buff_id: int

class ReqUpgradeActivityLevel(_Message):
    activity_id: int
    group: int
    count: int

class ReqUpgradeCharacter(_Message):
    character_id: int

class ReqUpgradeVillageBuilding(_Message):
    building_id: int
    activity_id: int

class ReqUseBagItem(_Message):
    item_id: int

class ReqUseCommonView(_Message):
    index: int

class ReqUseGiftCode(_Message):
    code: str

class ReqUserComplain(_Message):
    target_id: int
    type: int
    content: str
    game_uuid: str
    round_info: "ReqUserComplain.GameRoundInfo"

    class GameRoundInfo(_Message):
        chang: int
        ju: int
        ben: int
        seat: int
        xun: int

class ReqUseTitle(_Message):
    title: int

class ReqVerificationIAPOrder(_Message):
    order_id: str
    transaction_id: str
    receipt_data: str
    account_id: int

class ReqVerifyCodeForSecure(_Message):
    code: str
    operation: int

class ReqVerifyMyCardOrder(_Message):
    order_id: str
    account_id: int

class ReqVerifySteamOrder(_Message):
    order_id: str
    account_id: int

class ReqVoteActivity(_Message):
    vote: int
    activity_id: int
    count: int

class ReqYostarDeleteAccount(_Message):
    server: int

class ResAccountActivityData(_Message):
    error: "Error"
    exchange_records: _MessageContainer["ExchangeRecord"]
    task_progress_list: _MessageContainer["TaskProgress"]
    accumulated_point_list: _MessageContainer["ActivityAccumulatedPointData"]
    rank_data_list: _MessageContainer["ActivityRankPointData"]
    flip_task_progress_list: _MessageContainer["TaskProgress"]
    sign_in_data: _MessageContainer["ResAccountActivityData.ActivitySignInData"]
    richman_data: _MessageContainer["ResAccountActivityData.ActivityRichmanData"]
    period_task_progress_list: _MessageContainer["TaskProgress"]
    random_task_progress_list: _MessageContainer["TaskProgress"]
    chest_up_data: _MessageContainer["ResAccountActivityData.ChestUpData"]
    sns_data: "ResAccountActivityData.ActivitySNSData"
    mine_data: _MessageContainer["MineActivityData"]
    rpg_data: _MessageContainer["RPGActivity"]
    arena_data: _MessageContainer["ActivityArenaData"]
    feed_data: _MessageContainer["FeedActivityData"]
    segment_task_progress_list: _MessageContainer["SegmentTaskProgress"]
    vote_records: _MessageContainer["VoteData"]
    spot_data: _MessageContainer["ActivitySpotData"]
    friend_gift_data: _MessageContainer["ActivityFriendGiftData"]
    upgrade_data: _MessageContainer["ActivityUpgradeData"]
    gacha_data: _MessageContainer["ActivityGachaUpdateData"]
    simulation_data: _MessageContainer["ActivitySimulationData"]
    combining_data: _MessageContainer["ActivityCombiningLQData"]
    village_data: _MessageContainer["ActivityVillageData"]
    festival_data: _MessageContainer["ActivityFestivalData"]
    island_data: _MessageContainer["ActivityIslandData"]
    story_data: _MessageContainer["ActivityStoryData"]
    choose_up_data: _MessageContainer["ActivityChooseUpData"]
    progress_reward_data: _MessageContainer["ActivityProgressRewardData"]
    quest_crew_data: _MessageContainer["ActivityQuestCrewData"]
    shoot_data: _MessageContainer["ActivityShootData"]
    bingo_data: _MessageContainer["ActivityBingoData"]
    snowball_data: _MessageContainer["ActivitySnowballData"]
    marathon_data: _MessageContainer["ActivityMarathonData"]
    choose_group_up_data: _MessageContainer["ActivityChooseGroupData"]
    mmo_data: _MessageContainer["ActivityMMOData"]
    chest_shop_discount_data: _MessageContainer["ChestShopDiscountActivityData"]

    class ActivitySignInData(_Message):
        activity_id: int
        sign_in_count: int
        last_sign_in_time: int

    class BuffData(_Message):
        type: int
        remain: int
        effect: int

    class ActivityRichmanData(_Message):
        activity_id: int
        location: int
        finished_count: int
        chest_position: int
        bank_save: int
        exp: int
        buff: _MessageContainer["ResAccountActivityData.BuffData"]

    class ChestUpData(_Message):
        id: int
        count: int

    class ActivitySNSData(_Message):
        blog: _MessageContainer["SNSBlog"]
        liked_id: _ScalarContainer[int]
        reply: _MessageContainer["SNSReply"]

class ResAccountChallengeRankInfo(_Message):
    error: "Error"
    season_info: _MessageContainer["ResAccountChallengeRankInfo.ChallengeRank"]

    class ChallengeRank(_Message):
        season: int
        rank: int
        level: int

class ResAccountCharacterInfo(_Message):
    unlock_list: _ScalarContainer[int]
    error: "Error"

class ResAccountInfo(_Message):
    error: "Error"
    account: "Account"
    room: "Room"

class ResAccountSettings(_Message):
    error: "Error"
    settings: _MessageContainer["AccountSetting"]

class ResAccountStates(_Message):
    error: "Error"
    states: _MessageContainer["AccountActiveState"]

class ResAccountStatisticInfo(_Message):
    error: "Error"
    statistic_data: _MessageContainer["AccountStatisticData"]
    detail_data: "AccountDetailStatisticV2"

class ResAchievement(_Message):
    error: "Error"
    progresses: _MessageContainer["AchievementProgress"]
    rewarded_group: _ScalarContainer[int]

class ResActivityBuff(_Message):
    error: "Error"
    buff_list: _MessageContainer["ActivityBuffData"]

class ResActivityList(_Message):
    error: "Error"
    activities: _MessageContainer["Activity"]

class ResAddCollectedGameRecord(_Message):
    error: "Error"

class ResAllcommonViews(_Message):
    views: _MessageContainer["ResAllcommonViews.Views"]
    use: int
    error: "Error"

    class Views(_Message):
        values: _MessageContainer["ViewSlot"]
        index: int
        name: str

class ResAmuletActivityFetchBrief(_Message):
    error: "Error"
    upgrade: "ActivityAmuletUpgradeData"
    illustrated_book: "ActivityAmuletIllustratedBookData"
    game_records: _MessageContainer["ActivityAmuletGameRecordData"]
    statistic: "ActivityAmuletStatisticData"

class ResAmuletActivityFetchInfo(_Message):
    error: "Error"
    data: "ActivityAmuletData"

class ResAmuletActivityMaintainInfo(_Message):
    error: "Error"
    mode: str

class ResAmuletEventResponse(_Message):
    error: "Error"
    events: _MessageContainer["AmuletEventData"]

class ResAnnouncement(_Message):
    error: "Error"
    announcements: _MessageContainer["Announcement"]
    sort: _ScalarContainer[int]
    read_list: _ScalarContainer[int]

class ResArenaReward(_Message):
    error: "Error"
    items: _MessageContainer["ResArenaReward.RewardItem"]

    class RewardItem(_Message):
        id: int
        count: int

class ResBagInfo(_Message):
    error: "Error"
    bag: "Bag"

class ResBingoActivityReceiveReward(_Message):
    error: "Error"
    execute_result: _MessageContainer["ExecuteResult"]
    cards: _MessageContainer["ActivityBingoCardData"]

class ResBuyFestivalProposal(_Message):
    error: "Error"
    new_proposal: "FestivalProposalData"

class ResBuyFromChestShop(_Message):
    error: "Error"
    chest_discount_activity: _MessageContainer["ChestShopDiscountActivityData"]

class ResBuyFromShop(_Message):
    error: "Error"
    rewards: _MessageContainer["RewardSlot"]

class ResChallengeLeaderboard(_Message):
    error: "Error"
    items: _MessageContainer["ResChallengeLeaderboard.Item"]
    self_rank: int

    class Item(_Message):
        account_id: int
        level: int
        nickname: str

class ResChallengeSeasonInfo(_Message):
    challenge_season_list: _MessageContainer["ResChallengeSeasonInfo.ChallengeInfo"]
    error: "Error"

    class ChallengeInfo(_Message):
        season_id: int
        start_time: int
        end_time: int
        state: int

class ResChangeCollectedGameRecordRemarks(_Message):
    error: "Error"

class ResCharacterInfo(_Message):
    error: "Error"
    characters: _MessageContainer["Character"]
    skins: _ScalarContainer[int]
    main_character_id: int
    send_gift_count: int
    send_gift_limit: int
    finished_endings: _ScalarContainer[int]
    rewarded_endings: _ScalarContainer[int]
    character_sort: _ScalarContainer[int]
    hidden_characters: _ScalarContainer[int]
    other_character_sort: _ScalarContainer[int]
    hidden_hands_view: _ScalarContainer[int]

class ResClientValue(_Message):
    datas: _MessageContainer["ResClientValue.Value"]
    recharged_count: int
    error: "Error"

    class Value(_Message):
        key: int
        value: int

class ResCollectedGameRecordList(_Message):
    error: "Error"
    record_list: _MessageContainer["RecordCollectedData"]
    record_collect_limit: int

class ResCombiningRecycleCraft(_Message):
    error: "Error"
    reward_items: _MessageContainer["ExecuteReward"]

class ResCommentSetting(_Message):
    error: "Error"
    comment_allow: int

class ResCommonView(_Message):
    error: "Error"
    slots: _MessageContainer["ResCommonView.Slot"]

    class Slot(_Message):
        slot: int
        value: int

class ResCommonViews(_Message):
    views: _MessageContainer["ViewSlot"]
    error: "Error"
    name: str

class ResCompleteActivityFlipTaskBatch(_Message):
    error: "Error"
    total_rewards: _MessageContainer["ExecuteReward"]

class ResCompleteSegmentTaskReward(_Message):
    error: "Error"
    rewards: _MessageContainer["ExecuteReward"]

class ResCompleteVillageTask(_Message):
    error: "Error"
    reward_items: _MessageContainer["ExecuteReward"]

class ResConnectionInfo(_Message):
    error: "Error"
    client_endpoint: "NetworkEndpoint"

class ResCreateAlipayAppOrder(_Message):
    error: "Error"
    alipay_url: str

class ResCreateAlipayOrder(_Message):
    error: "Error"
    alipay_url: str

class ResCreateAlipayScanOrder(_Message):
    error: "Error"
    qrcode_buffer: str
    order_id: str
    qr_code: str

class ResCreateBillingOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateCustomizedContest(_Message):
    error: "Error"
    unique_id: int

class ResCreateDmmOrder(_Message):
    error: "Error"
    order_id: str
    transaction_id: str
    dmm_user_id: str
    token: str
    callback_url: str
    request_time: str
    dmm_app_id: str

class ResCreateENAlipayOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateENJCBOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateENMasterCardOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateENPaypalOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateENVisaOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateGameObserveAuth(_Message):
    error: "Error"
    token: str
    location: str

class ResCreateIAPOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateJPAuOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateJPCreditCardOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateJPDocomoOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateJPGMOOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateJPPaypalOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateJPPayPayOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateJPSoftbankOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateJPWebMoneyOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateKRAlipayOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateKRJCBOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateKRMasterCardOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateKRPaypalOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateKRVisaOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateMyCardOrder(_Message):
    error: "Error"
    auth_code: str
    order_id: str

class ResCreatePaypalOrder(_Message):
    error: "Error"
    order_id: str
    url: str

class ResCreateRoom(_Message):
    error: "Error"
    room: "Room"

class ResCreateSeerReport(_Message):
    error: "Error"
    seer_report: "SeerBrief"

class ResCreateSteamOrder(_Message):
    error: "Error"
    order_id: str
    platform_order_id: str

class ResCreateWechatAppOrder(_Message):
    error: "Error"
    call_wechat_app_param: "ResCreateWechatAppOrder.CallWechatAppParam"

    class CallWechatAppParam(_Message):
        appid: str
        partnerid: str
        prepayid: str
        package: str
        noncestr: str
        timestamp: str
        sign: str

class ResCreateWechatNativeOrder(_Message):
    error: "Error"
    qrcode_buffer: str
    order_id: str

class ResCreateXsollaOrder(_Message):
    error: "Error"
    order_id: str
    url: str

class ResCreateYostarOrder(_Message):
    error: "Error"
    order_id: str

class ResCreateYostarV4SDKOrder(_Message):
    error: "Error"
    order_id: str
    notify_url: str
    extra_data: str

class ResCurrentMatchInfo(_Message):
    error: "Error"
    matches: _MessageContainer["ResCurrentMatchInfo.CurrentMatchInfo"]

    class CurrentMatchInfo(_Message):
        mode_id: int
        playing_count: int

class ResDailySignInInfo(_Message):
    error: "Error"
    sign_in_days: int

class ResDailyTask(_Message):
    error: "Error"
    progresses: _MessageContainer["TaskProgress"]
    has_refresh_count: bool
    max_daily_task_count: int
    refresh_count: int

class ResDeleteAccount(_Message):
    error: "Error"
    delete_time: int

class ResDigMine(_Message):
    error: "Error"
    map: _MessageContainer["MineReward"]
    reward: _MessageContainer["RewardSlot"]

class ResDMMPreLogin(_Message):
    parameter: str
    error: "Error"

class ResDoActivitySignIn(_Message):
    error: "Error"
    rewards: _MessageContainer["ResDoActivitySignIn.RewardData"]
    sign_in_count: int

    class RewardData(_Message):
        resource_id: int
        count: int

class ResEnterCustomizedContest(_Message):
    error: "Error"
    detail_info: "CustomizedContestDetail"
    player_report: "CustomizedContestPlayerReport"
    is_followed: bool
    state: int
    is_admin: bool
    game_plan: "CustomizedContestGamePlan"
    disable_chat_room: bool

class ResExchangeActivityItem(_Message):
    error: "Error"
    execute_reward: _MessageContainer["ExecuteReward"]

class ResFastLogin(_Message):
    error: "Error"
    game_info: "GameConnectInfo"
    room: "Room"

class ResFeedActivityFeed(_Message):
    error: "Error"
    items: _MessageContainer["ResFeedActivityFeed.RewardItem"]
    feed_count: int

    class RewardItem(_Message):
        id: int
        count: int

class ResFetchABMatch(_Message):
    error: "Error"
    match_id: int
    match_count: int
    buy_in_count: int
    point: int
    rewarded: bool
    match_max_point: _MessageContainer["ResFetchABMatch.MatchPoint"]
    quit: bool

    class MatchPoint(_Message):
        match_id: int
        point: int

class ResFetchAccountGameHuRecords(_Message):
    error: "Error"
    records: _MessageContainer["ResFetchAccountGameHuRecords.GameHuRecords"]

    class GameHuRecords(_Message):
        chang: int
        ju: int
        ben: int
        title_id: int
        hands: _ScalarContainer[str]
        ming: _ScalarContainer[str]
        hupai: str
        hu_fans: _ScalarContainer[int]

class ResFetchAccountInfoExtra(_Message):
    error: "Error"
    recent_games: _MessageContainer["ResFetchAccountInfoExtra.AccountInfoGameRecord"]
    hu_type_details: _MessageContainer["ResFetchAccountInfoExtra.GameHuTypeDetail"]
    game_rank_details: _MessageContainer["ResFetchAccountInfoExtra.AccountGameRankDetail"]

    class AccountInfoGameRecord(_Message):
        uuid: str
        start_time: int
        end_time: int
        tag: int
        sub_tag: int
        rank: int
        final_point: int
        results: _MessageContainer["ResFetchAccountInfoExtra.AccountInfoGameRecord.AccountGameResult"]

        class AccountGameResult(_Message):
            rank: int
            account_id: int
            nickname: str
            verified: int
            grading_score: int
            final_point: int
            seat: int
            level: "AccountLevel"
            level3: "AccountLevel"
            origin_mr: int
            final_mr: int
            origin_mr_rank: int
            peak_template_id: int
            rank_display_preference: int

    class GameHuTypeDetail(_Message):
        type: int
        count: int

    class AccountGameRankDetail(_Message):
        rank: int
        count: int

class ResFetchAchievementRate(_Message):
    rate: _MessageContainer["ResFetchAchievementRate.AchievementRate"]
    error: "Error"

    class AchievementRate(_Message):
        id: int
        rate: int

class ResFetchActivityFlipInfo(_Message):
    rewards: _ScalarContainer[int]
    count: int
    error: "Error"

class ResFetchActivityInterval(_Message):
    error: "Error"
    result: _MessageContainer["ResFetchActivityInterval.ActivityInterval"]

    class ActivityInterval(_Message):
        activity_id: int
        interval: int

class ResFetchActivityRank(_Message):
    error: "Error"
    items: _MessageContainer["ResFetchActivityRank.ActivityRankItem"]
    self: "ResFetchActivityRank.ActivityRankItem"

    class ActivityRankItem(_Message):
        account_id: int
        score: int
        data: str
        rank: int

class ResFetchAmuletActivityData(_Message):
    error: "Error"
    data: "ActivityAmuletData"

class ResFetchAnnualReportInfo(_Message):
    error: "Error"
    start_time: int
    end_time: int

class ResFetchBannerActivityData(_Message):
    error: "Error"
    activity_list: _MessageContainer["BannerActivityData"]

class ResFetchBingoActivityData(_Message):
    error: "Error"
    data: "ActivityBingoData"

class ResFetchChallengeInfo(_Message):
    error: "Error"
    task_progress: _MessageContainer["TaskProgress"]
    refresh_count: int
    level: int
    match_count: int
    ticket_id: int
    rewarded_season: _ScalarContainer[int]

class ResFetchChestInfo(_Message):
    error: "Error"
    chest_info: "ChestInfoDataV3"

class ResFetchCommentContent(_Message):
    error: "Error"
    comments: _MessageContainer["CommentItem"]

class ResFetchCommentList(_Message):
    error: "Error"
    comment_allow: int
    comment_id_list: _ScalarContainer[int]
    last_read_id: int

class ResFetchContestPlayerRank(_Message):
    error: "Error"
    total: int
    rank: _MessageContainer["ResFetchContestPlayerRank.SeasonRank"]
    player_data: "ResFetchContestPlayerRank.PlayerData"

    class ContestPlayerAccountData(_Message):
        total_game_count: int
        recent_games: _MessageContainer["ResFetchContestPlayerRank.ContestPlayerAccountData.ContestGameResult"]
        highest_series_points: _MessageContainer["ResFetchContestPlayerRank.ContestPlayerAccountData.ContestSeriesGameResult"]
        accumulate_point: int

        class ContestGameResult(_Message):
            rank: int
            total_point: int

        class ContestSeriesGameResult(_Message):
            key: int
            results: _MessageContainer["ResFetchContestPlayerRank.ContestPlayerAccountData.ContestGameResult"]

    class SeasonRank(_Message):
        account_id: int
        nickname: str
        data: "ResFetchContestPlayerRank.ContestPlayerAccountData"
        team_name: str
        modify_score: int
        rank: int
        rank_percent: int

    class PlayerData(_Message):
        rank: int
        data: "ResFetchContestPlayerRank.ContestPlayerAccountData"
        team_name: str
        modify_score: int
        rank_percent: int

class ResFetchContestTeamMember(_Message):
    error: "Error"
    total: int
    rank: _MessageContainer["ResFetchContestTeamMember.ContestTeamMemberRank"]

    class ContestTeamMemberRank(_Message):
        account_id: int
        total_game_count: int
        total_score: int
        nickname: str

class ResFetchContestTeamRank(_Message):
    error: "Error"
    total: int
    rank: _MessageContainer["ResFetchContestTeamRank.SeasonTeamRank"]
    self_team_rank: "ResFetchContestTeamRank.SeasonTeamRank"

    class ContestTeamData(_Message):
        total_point: int
        total_game_count: int
        member_count: int

    class SeasonTeamRank(_Message):
        team_id: int
        name: str
        data: "ResFetchContestTeamRank.ContestTeamData"
        rank: int
        rank_percent: int

class ResFetchCustomizedContestAuthInfo(_Message):
    error: "Error"
    observer_level: int

class ResFetchCustomizedContestByContestId(_Message):
    error: "Error"
    contest_info: "CustomizedContestAbstract"

class ResFetchCustomizedContestGameLiveList(_Message):
    error: "Error"
    live_list: _MessageContainer["GameLiveHead"]

class ResFetchCustomizedContestGameRecords(_Message):
    error: "Error"
    next_index: int
    record_list: _MessageContainer["RecordGame"]

class ResFetchCustomizedContestList(_Message):
    error: "Error"
    contests: _MessageContainer["CustomizedContestBase"]
    follow_contests: _MessageContainer["CustomizedContestBase"]

class ResFetchCustomizedContestOnlineInfo(_Message):
    error: "Error"
    online_player: int

class ResFetchDailySignActivityData(_Message):
    error: "Error"
    activity_list: _MessageContainer["ResFetchDailySignActivityData.DailySignActivityData"]

    class DailySignActivityReward(_Message):
        id: int
        count: int

    class DailySignActivityDay(_Message):
        day: int
        rewards: _MessageContainer["ResFetchDailySignActivityData.DailySignActivityReward"]

    class DailySignActivityData(_Message):
        activity_id: int
        days: _MessageContainer["ResFetchDailySignActivityData.DailySignActivityDay"]
        type: int

class ResFetchFriendGiftActivityData(_Message):
    error: "Error"
    list: _MessageContainer["ResFetchFriendGiftActivityData.FriendData"]

    class ItemCountData(_Message):
        item: int
        count: int

    class FriendData(_Message):
        account_id: int
        items: _MessageContainer["ResFetchFriendGiftActivityData.ItemCountData"]
        receive_count: int

class ResFetchGamingInfo(_Message):
    error: "Error"
    game_info: "GameConnectInfo"

class ResFetchInfo(_Message):
    error: "Error"
    server_time: "ResServerTime"
    server_setting: "ResServerSettings"
    client_value: "ResClientValue"
    friend_list: "ResFriendList"
    friend_apply_list: "ResFriendApplyList"
    recent_friend: "ResFetchrecentFriend"
    mail_info: "ResMailInfo"
    receive_coin_info: "ResReviveCoinInfo"
    title_list: "ResTitleList"
    bag_info: "ResBagInfo"
    shop_info: "ResShopInfo"
    shop_interval: "ResFetchShopInterval"
    activity_data: "ResAccountActivityData"
    activity_interval: "ResFetchActivityInterval"
    activity_buff: "ResActivityBuff"
    vip_reward: "ResVipReward"
    month_ticket_info: "ResMonthTicketInfo"
    achievement: "ResAchievement"
    comment_setting: "ResCommentSetting"
    account_settings: "ResAccountSettings"
    mod_nickname_time: "ResModNicknameTime"
    misc: "ResMisc"
    announcement: "ResAnnouncement"
    activity_list: "ResActivityList"
    character_info: "ResCharacterInfo"
    all_common_views: "ResAllcommonViews"
    collected_game_record_list: "ResCollectedGameRecordList"
    maintain_notice: "ResFetchMaintainNotice"
    random_character: "ResRandomCharacter"
    maintenance_info: "ResFetchServerMaintenanceInfo"
    seer_info: "ResFetchSeerInfo"
    annual_report_info: "ResFetchAnnualReportInfo"
    recharge_info: "ResFetchRechargeInfo"
    peak_season_data: "ResPeakSeasonData"
    chest_info: "ResFetchChestInfo"

class ResFetchJPCommonCreditCardOrder(_Message):
    error: "Error"

class ResFetchLastPrivacy(_Message):
    error: "Error"
    privacy: _MessageContainer["ResFetchLastPrivacy.PrivacyInfo"]

    class PrivacyInfo(_Message):
        type: int
        version: str

class ResFetchMaintainNotice(_Message):
    error: "Error"
    notice: "MaintainNotice"

class ResFetchManagerCustomizedContest(_Message):
    error: "Error"
    name: str
    open_show: int
    game_rule_setting: "GameMode"
    start_time: int
    end_time: int
    auto_match: int
    rank_rule: int
    check_state: int
    checking_name: str
    contest_setting: "ContestSetting"
    rank_type: int
    season: "ResFetchManagerCustomizedContest.SeasonInfo"
    match_start_time: int
    match_end_time: int
    version: int

    class SeasonInfo(_Message):
        create_time: int
        start_time: int
        end_time: int

class ResFetchManagerCustomizedContestList(_Message):
    error: "Error"
    contests: _MessageContainer["CustomizedContestBase"]

class ResFetchOauth2(_Message):
    error: "Error"
    openid: str

class ResFetchOBToken(_Message):
    error: "Error"
    token: str
    create_time: int
    delay: int
    start_time: int

class ResFetchPhoneLoginBind(_Message):
    error: "Error"
    phone_login: int

class ResFetchProgressRewardActivityInfo(_Message):
    error: "Error"
    progress: int

class ResFetchQuestionnaireDetail(_Message):
    error: "Error"
    detail: "QuestionnaireDetail"

class ResFetchQuestionnaireList(_Message):
    error: "Error"
    list: _MessageContainer["QuestionnaireBrief"]
    finished_list: _ScalarContainer[int]

class ResFetchQueueInfo(_Message):
    error: "Error"
    remain: int
    rank: int

class ResFetchRankPointLeaderboard(_Message):
    error: "Error"
    items: _MessageContainer["ResFetchRankPointLeaderboard.Item"]
    last_refresh_time: int

    class Item(_Message):
        account_id: int
        rank: int
        view: "PlayerBaseView"
        point: int

class ResFetchReadyPlayerList(_Message):
    error: "Error"
    list: _MessageContainer["ResFetchReadyPlayerList.Player"]

    class Player(_Message):
        account_id: int
        nickname: str
        team_name: str

class ResFetchrecentFriend(_Message):
    error: "Error"
    account_list: _ScalarContainer[int]

class ResFetchRechargeInfo(_Message):
    error: "Error"
    time_range: _ScalarContainer[int]
    recharged_list: _ScalarContainer[int]
    now: int

class ResFetchRefundOrder(_Message):
    error: "Error"
    orders: _MessageContainer["ResFetchRefundOrder.OrderInfo"]
    clear_deadline: int
    message: _MessageContainer["I18nContext"]

    class OrderInfo(_Message):
        success_time: int
        goods_id: int
        cleared: int
        order_id: str

class ResFetchRollingNotice(_Message):
    error: "Error"
    notice: "RollingNotice"

class ResFetchRPGBattleHistory(_Message):
    error: "Error"
    battle_result: _MessageContainer["ResFetchRPGBattleHistory.BattleResult"]
    start_state: "RPGState"
    current_state: "RPGState"

    class BattleResult(_Message):
        chang: int
        ju: int
        ben: int
        target: int
        damage: int
        heal: int
        monster_seq: int
        chain_atk: int
        killed: int
        is_luk: int
        is_dex: int
        is_extra: int
        reward: str
        uuid: str
        points: int
        is_zimo: int

class ResFetchRPGBattleHistoryV2(_Message):
    error: "Error"
    battle_result: _MessageContainer["ResFetchRPGBattleHistoryV2.BattleResultV2"]
    start_state: "RPGState"
    current_state: "RPGState"
    recent_battle_result: _MessageContainer["ResFetchRPGBattleHistoryV2.BattleResultV2"]

    class BattleResultV2(_Message):
        chang: int
        ju: int
        ben: int
        damage: int
        monster_seq: int
        killed: int
        buff: _MessageContainer["ActivityBuffData"]
        points: int
        uuid: str

class ResFetchSeerInfo(_Message):
    error: "Error"
    remain_count: int
    date_limit: int
    expire_time: int

class ResFetchSeerReport(_Message):
    error: "Error"
    report: "SeerReport"

class ResFetchSeerReportList(_Message):
    error: "Error"
    seer_report_list: _MessageContainer["SeerBrief"]

class ResFetchSelfGamePointRank(_Message):
    error: "Error"
    self_rate: int

class ResFetchServerMaintenanceInfo(_Message):
    function_maintenance: _MessageContainer["ResFetchServerMaintenanceInfo.ServerFunctionMaintenanceInfo"]
    activity_maintenance: _MessageContainer["ResFetchServerMaintenanceInfo.ServerActivityMaintenanceInfo"]

    class ServerFunctionMaintenanceInfo(_Message):
        name: str
        open: bool

    class ServerActivityMaintenanceInfo(_Message):
        activity_type: str
        open: bool

class ResFetchShopInterval(_Message):
    error: "Error"
    result: _MessageContainer["ResFetchShopInterval.ShopInterval"]

    class ShopInterval(_Message):
        group_id: int
        interval: int

class ResFetchSimulationGameRank(_Message):
    error: "Error"
    rank: _MessageContainer["ResFetchSimulationGameRank.RankInfo"]

    class RankInfo(_Message):
        character: int
        score: float

class ResFetchSimulationGameRecord(_Message):
    error: "Error"
    messages: _MessageContainer["ActivitySimulationGameRecordMessage"]

class ResFetchVoteActivity(_Message):
    error: "Error"
    update_time: int
    data: _MessageContainer["ResFetchVoteActivity.VoteRankData"]

    class VoteRankData(_Message):
        id: int
        share: int

class ResFinishCombiningOrder(_Message):
    error: "Error"
    reward_items: _MessageContainer["ExecuteReward"]

class ResFriendApplyList(_Message):
    error: "Error"
    applies: _MessageContainer["ResFriendApplyList.FriendApply"]

    class FriendApply(_Message):
        account_id: int
        apply_time: int

class ResFriendList(_Message):
    error: "Error"
    friends: _MessageContainer["Friend"]
    friend_max_count: int
    friend_count: int

class ResGameLiveInfo(_Message):
    error: "Error"
    left_start_seconds: int
    live_head: "GameLiveHead"
    segments: _MessageContainer["GameLiveSegmentUri"]
    now_millisecond: int

class ResGameLiveLeftSegment(_Message):
    error: "Error"
    live_state: int
    segments: _MessageContainer["GameLiveSegmentUri"]
    now_millisecond: int
    segment_end_millisecond: int

class ResGameLiveList(_Message):
    error: "Error"
    live_list: _MessageContainer["GameLiveHead"]

class ResGamePointRank(_Message):
    error: "Error"
    rank: _MessageContainer["ResGamePointRank.RankInfo"]
    self_rank: int

    class RankInfo(_Message):
        account_id: int
        point: int

class ResGameRecord(_Message):
    error: "Error"
    head: "RecordGame"
    data: bytes
    data_url: str

class ResGameRecordList(_Message):
    error: "Error"
    total_count: int
    record_list: _MessageContainer["RecordGame"]

class ResGameRecordListV2(_Message):
    error: "Error"
    iterator: str
    iterator_expire: int
    actual_begin_time: int
    actual_end_time: int

class ResGameRecordsDetail(_Message):
    error: "Error"
    record_list: _MessageContainer["RecordGame"]

class ResGameRecordsDetailV2(_Message):
    error: "Error"
    entries: _MessageContainer["RecordListEntry"]

class ResGenerateAnnualReportToken(_Message):
    error: "Error"
    token: str
    url: str

class ResGenerateCombiningCraft(_Message):
    error: "Error"
    pos: int
    craft_id: int

class ResGenerateContestManagerLoginCode(_Message):
    error: "Error"
    code: str

class ResGetFriendVillageData(_Message):
    error: "Error"
    list: _MessageContainer["ResGetFriendVillageData.FriendVillageData"]

    class FriendVillageData(_Message):
        account_id: int
        level: int

class ResIDCardInfo(_Message):
    error: "Error"
    is_authed: bool
    country: str

class ResJoinCustomizedContestChatRoom(_Message):
    error: "Error"
    token: str

class ResJoinRoom(_Message):
    error: "Error"
    room: "Room"

class ResLevelLeaderboard(_Message):
    error: "Error"
    items: _MessageContainer["ResLevelLeaderboard.Item"]
    self_rank: int

    class Item(_Message):
        account_id: int
        level: "AccountLevel"

class ResLikeSNS(_Message):
    error: "Error"
    is_liked: int

class ResLogin(_Message):
    error: "Error"
    account_id: int
    account: "Account"
    game_info: "GameConnectInfo"
    has_unread_announcement: bool
    access_token: str
    signup_time: int
    is_id_card_authed: bool
    country: str
    logined_version: _ScalarContainer[int]
    rewarded_version: _ScalarContainer[int]

class ResLogout(_Message):
    error: "Error"

class ResMailInfo(_Message):
    error: "Error"
    mails: _MessageContainer["Mail"]

class ResMajClubActivityCommon(_Message):
    error: "Error"
    changes: "ActivityMajClubChanges"

class ResMajClubActivityFetchData(_Message):
    error: "Error"
    data: "ActivityMajClubData"

class ResMajClubActivityFinishDay(_Message):
    error: "Error"
    changes: "ActivityMajClubChanges"
    result: int

class ResMajClubActivityStartDay(_Message):
    error: "Error"
    changes: "ActivityMajClubChanges"
    customers: _MessageContainer["ActivityMajClubCustomerData"]

class ResMajWorkshopActivityCollect(_Message):
    error: "Error"
    changes: "ActivityMajWorkshopChanges"

class ResMajWorkshopActivityCraft(_Message):
    error: "Error"
    changes: "ActivityMajWorkshopChanges"
    greate_craft_id: int
    greate_success: bool
    greate_success_craft: _ScalarContainer[int]

class ResMajWorkshopActivityFetchData(_Message):
    error: "Error"
    data: "ActivityMajWorkshopData"

class ResMajWorkshopActivityGardenRestore(_Message):
    error: "Error"
    changes: "ActivityMajWorkshopChanges"

class ResMajWorkshopActivityGardenRestoreAndCollect(_Message):
    error: "Error"
    changes: "ActivityMajWorkshopChanges"

class ResMajWorkshopActivityQuickCraft(_Message):
    error: "Error"
    changes: "ActivityMajWorkshopChanges"

class ResMajWorkshopActivityRead(_Message):
    error: "Error"
    changes: "ActivityMajWorkshopChanges"

class ResMajWorkshopActivityRecovery(_Message):
    error: "Error"
    changes: "ActivityMajWorkshopChanges"
    extra_reward: _MessageContainer["ExecuteReward"]

class ResMajWorkshopActivitySetSelectedOrder(_Message):
    error: "Error"
    changes: "ActivityMajWorkshopChanges"

class ResMajWorkshopActivitySubmitOrder(_Message):
    error: "Error"
    success: bool
    changes: "ActivityMajWorkshopChanges"

class ResMajWorkshopActivityUnderstandOrder(_Message):
    error: "Error"
    changes: "ActivityMajWorkshopChanges"

class ResMarathonActivityFinishRace(_Message):
    error: "Error"
    highest_record: "MarathonGameRecord"
    rewards: _MessageContainer["ExecuteReward"]

class ResMarathonActivityStartRace(_Message):
    error: "Error"
    random_seed: int
    race_id: str

class ResMisc(_Message):
    error: "Error"
    recharged_list: _ScalarContainer[int]
    verified_hidden: int
    verified_value: int
    disable_room_random_bot_char: int

class ResMMOActivityDebugSetTeamCandidate(_Message):
    error: "Error"
    changes: "ActivityMMODataChanges"

class ResMMOActivityEquipFusion(_Message):
    error: "Error"
    result: int
    changes: "ActivityMMODataChanges"

class ResMMOActivityFetchData(_Message):
    error: "Error"
    mmo_data: "ActivityMMOData"

class ResMMOActivityFinishBattle(_Message):
    error: "Error"
    changes: "ActivityMMODataChanges"
    rewards: _MessageContainer["ExecuteReward"]

class ResMMOActivityReceiveSupportReward(_Message):
    error: "Error"
    rewards: _MessageContainer["ExecuteReward"]
    changes: "ActivityMMODataChanges"
    support_count: int
    total_support_count: int

class ResMMOActivitySetCharacter(_Message):
    error: "Error"
    changes: "ActivityMMODataChanges"

class ResMMOActivitySetEquip(_Message):
    error: "Error"
    changes: "ActivityMMODataChanges"

class ResMMOActivitySetTeamMember(_Message):
    error: "Error"
    changes: "ActivityMMODataChanges"

class ResMMOActivityStartBattle(_Message):
    error: "Error"
    actions: _MessageContainer["ResMMOActivityStartBattle.MMOActivityBattleAction"]
    units: _MessageContainer["ResMMOActivityStartBattle.MMOActivityBattleUnit"]
    changes: "ActivityMMODataChanges"
    result: int

    class MMOActivityBattleAction(_Message):
        type: int
        target: int
        # 字段名 'from' 是 Python 关键字，无法声明为属性
        value: int
        tick: int
        critical: int

    class MMOActivityBattleUnit(_Message):
        id: int
        hp: int
        equipments: _ScalarContainer[int]

class ResMMOActivityUpdatehFriendList(_Message):
    error: "Error"
    friend_list: _MessageContainer["MMOActivityTeamCandidateData"]
    random_friends: _MessageContainer["MMOActivityTeamCandidateData"]
    npc_list: _MessageContainer["MMOActivityTeamCandidateData"]
    expire_time: int
    changes: "ActivityMMODataChanges"

class ResModNicknameTime(_Message):
    last_mod_time: int
    error: "Error"

class ResMonthTicketInfo(_Message):
    month_ticket_info: "MonthTicketInfo"
    error: "Error"

class ResMoveCombiningCraft(_Message):
    error: "Error"
    pos: int
    combined: int
    craft_id: int
    bonus: "ResMoveCombiningCraft.BonusData"

    class BonusData(_Message):
        craft_id: int
        pos: int

class ResMultiAccountBrief(_Message):
    error: "Error"
    players: _MessageContainer["PlayerBaseView"]

class ResMutiChallengeLevel(_Message):
    error: "Error"
    items: _MessageContainer["ResMutiChallengeLevel.Item"]

    class Item(_Message):
        account_id: int
        level: int

class ResNextGameRecordList(_Message):
    error: "Error"
    next: bool
    entries: _MessageContainer["RecordListEntry"]
    iterator_expire: int
    next_end_time: int

class ResNextRoundVillage(_Message):
    error: "Error"
    activity_data: "ActivityVillageData"

class ResOauth2Auth(_Message):
    error: "Error"
    access_token: str

class ResOauth2Check(_Message):
    error: "Error"
    has_account: bool

class ResOauth2Signup(_Message):
    error: "Error"

class ResOpenAllRewardItem(_Message):
    error: "Error"
    results: _MessageContainer["OpenResult"]

class ResOpenChest(_Message):
    error: "Error"
    results: _MessageContainer["OpenResult"]
    total_open_count: int
    chest_replace_up: _MessageContainer["ResOpenChest.ChestReplaceCountData"]
    chest_info: "ChestInfoDataV3"

    class ChestReplaceCountData(_Message):
        id: int
        count: int

class ResOpenGacha(_Message):
    error: "Error"
    result_list: _ScalarContainer[int]
    reward_items: _MessageContainer["ExecuteReward"]
    sp_reward_items: _MessageContainer["ExecuteReward"]
    remain_count: int

class ResOpenPreChestItem(_Message):
    error: "Error"
    results: _MessageContainer["OpenResult"]

class ResOpenRandomRewardItem(_Message):
    error: "Error"
    results: _MessageContainer["OpenResult"]

class ResPayMonthTicket(_Message):
    error: "Error"
    resource_id: int
    resource_count: int

class ResPeakSeasonData(_Message):
    error: "Error"
    peak_mr_list: _MessageContainer["ResPeakSeasonData.PeakMrEntry"]
    rank_display_preference: int

    class PeakMrEntry(_Message):
        category: int
        season_id: int
        mr: int
        game_count: int
        invitation_confirmed: bool
        rank: int

class ResPlatformBillingProducts(_Message):
    error: "Error"
    products: _MessageContainer["BillingProduct"]

class ResProgressRewardActivityReceive(_Message):
    error: "Error"
    reward_items: _MessageContainer["ExecuteReward"]

class ResQuestCrewActivityFeed(_Message):
    error: "Error"
    value_changes: "ActivityQuestCrewChanges"
    execute_result: _MessageContainer["ExecuteResult"]

class ResQuestCrewActivityHire(_Message):
    error: "Error"
    value_changes: "ActivityQuestCrewChanges"
    execute_result: _MessageContainer["ExecuteResult"]

class ResQuestCrewActivityRefreshMarket(_Message):
    error: "Error"
    value_changes: "ActivityQuestCrewChanges"
    execute_result: _MessageContainer["ExecuteResult"]

class ResQuestCrewActivityStartQuest(_Message):
    error: "Error"
    result: int
    value_changes: "ActivityQuestCrewChanges"
    effect_info: _MessageContainer["ResQuestCrewActivityStartQuest.ActivityQuestCrewEffectInfo"]

    class ActivityQuestCrewEffectInfo(_Message):
        member_id: int
        effect_id: int
        result: "ActivityQuestCrewEffectResult"

class ResRandomCharacter(_Message):
    error: "Error"
    enabled: bool
    pool: _MessageContainer["RandomCharacter"]

class ResReadSNS(_Message):
    error: "Error"
    sns_content: "SNSBlog"

class ResReceiveAchievementGroupReward(_Message):
    error: "Error"
    execute_reward: _MessageContainer["ExecuteReward"]

class ResReceiveAchievementReward(_Message):
    error: "Error"
    execute_reward: _MessageContainer["ExecuteReward"]

class ResReceiveActivityFlipTask(_Message):
    count: int
    error: "Error"

class ResReceiveActivityFlipTaskBatch(_Message):
    error: "Error"
    count: int

class ResReceiveActivitySpotReward(_Message):
    error: "Error"
    items: _MessageContainer["ResReceiveActivitySpotReward.RewardItem"]

    class RewardItem(_Message):
        id: int
        count: int

class ResReceiveAllActivityGift(_Message):
    error: "Error"
    rewards: _MessageContainer["ExecuteReward"]
    receive_gift: _MessageContainer["ResReceiveAllActivityGift.ReceiveRewards"]

    class ReceiveRewards(_Message):
        id: int
        from_account_id: int
        item_id: int
        count: int

class ResReceiveChallengeRankReward(_Message):
    rewards: _MessageContainer["ResReceiveChallengeRankReward.Reward"]
    error: "Error"

    class Reward(_Message):
        resource_id: int
        count: int

class ResReceiveCharacterRewards(_Message):
    error: "Error"
    items: _MessageContainer["ResReceiveCharacterRewards.RewardItem"]

    class RewardItem(_Message):
        id: int
        count: int

class ResReceiveRPGRewards(_Message):
    error: "Error"
    items: _MessageContainer["ResReceiveRPGRewards.RewardItem"]

    class RewardItem(_Message):
        id: int
        count: int

class ResReceiveUpgradeActivityReward(_Message):
    error: "Error"
    rewards: _MessageContainer["ExecuteReward"]

class ResReceiveVillageBuildingReward(_Message):
    error: "Error"
    reward_items: _MessageContainer["ExecuteReward"]

class ResReceiveVillageTripReward(_Message):
    error: "Error"
    reward_items: _MessageContainer["ExecuteReward"]

class ResRecoverCombiningRecycle(_Message):
    error: "Error"
    craft_id: int
    pos: int

class ResRefreshChallenge(_Message):
    error: "Error"
    task_progress: _MessageContainer["TaskProgress"]
    refresh_count: int
    level: int
    match_count: int
    ticket_id: int

class ResRefreshDailyTask(_Message):
    error: "Error"
    progress: "TaskProgress"
    refresh_count: int

class ResRefreshGameObserveAuth(_Message):
    error: "Error"
    ttl: int

class ResRefreshZHPShop(_Message):
    error: "Error"
    zhp: "ZHPShop"

class ResRemoveCollectedGameRecord(_Message):
    error: "Error"

class ResReplySNS(_Message):
    error: "Error"
    sns_reply: "SNSReply"

class ResResolveFestivalActivityEvent(_Message):
    error: "Error"
    effected_buff: _ScalarContainer[int]
    reward_items: _MessageContainer["ExecuteResult"]
    ending_id: int
    level: int

class ResResolveFestivalActivityProposal(_Message):
    error: "Error"
    effected_buff: _ScalarContainer[int]
    result: int
    reward_items: _MessageContainer["ExecuteResult"]
    level: int

class ResReviveCoinInfo(_Message):
    error: "Error"
    has_gained: bool

class ResRichmanChestInfo(_Message):
    items: _MessageContainer["ResRichmanChestInfo.ItemData"]
    error: "Error"

    class ItemData(_Message):
        id: int
        count: int

class ResRichmanNextMove(_Message):
    paths: _MessageContainer["ResRichmanNextMove.PathData"]
    dice: int
    location: int
    finished_count: int
    step: int
    buff: _MessageContainer["ResRichmanNextMove.BuffData"]
    bank_save: int
    chest_position: int
    exp: int
    bank_save_add: int
    error: "Error"

    class RewardData(_Message):
        resource_id: int
        count: int
        origin_count: int
        type: int

    class PathData(_Message):
        location: int
        rewards: _MessageContainer["ResRichmanNextMove.RewardData"]
        events: _ScalarContainer[int]

    class BuffData(_Message):
        type: int
        remain: int
        effect: int

class ResSearchAccountbyEidLobby(_Message):
    error: "Error"
    account_id: int

class ResSearchAccountById(_Message):
    error: "Error"
    player: "PlayerBaseView"

class ResSearchAccountByPattern(_Message):
    error: "Error"
    is_finished: bool
    match_accounts: _ScalarContainer[int]
    decode_id: int

class ResSeasonInfo(_Message):
    error: "Error"
    season_list: _MessageContainer["ResSeasonInfo.SeasonInfo"]

    class SeasonInfo(_Message):
        season_type: int
        season_id: int
        start_time: int
        end_time: int
        state: int
        template_id: int

class ResSeasonLeaderboard(_Message):
    error: "Error"
    items: _MessageContainer["ResSeasonLeaderboard.Item"]
    self_rank: int

    class Item(_Message):
        account_id: int
        score: int
        count: int
        data: str

class ResSelfRoom(_Message):
    error: "Error"
    room: "Room"

class ResSendActivityGiftToFriend(_Message):
    error: "Error"
    send_gift_count: int

class ResSendGiftToCharacter(_Message):
    error: "Error"
    level: int
    exp: int

class ResServerSettings(_Message):
    settings: "ServerSettings"
    error: "Error"

class ResServerTime(_Message):
    server_time: int
    error: "Error"

class ResSetHiddenCharacter(_Message):
    error: "Error"
    hidden_characters: _ScalarContainer[int]

class ResSetHiddenHandsView(_Message):
    error: "Error"
    hidden_hands_view: _ScalarContainer[int]

class ResSetVillageWorker(_Message):
    error: "Error"
    building: "VillageBuildingData"
    update_time: int

class ResShootActivityAttackEnemies(_Message):
    error: "Error"
    records: _MessageContainer["ResShootActivityAttackEnemies.ActivityShootAttackRecord"]
    value_change: "ActivityShootValueChange"

    class ActivityShootAttackRecord(_Message):
        position: int
        enemy: "ActivityShootEnemyInfo"
        level: int
        reward_ids: _ScalarContainer[int]
        rewards: _MessageContainer["ExecuteReward"]

class ResShopInfo(_Message):
    error: "Error"
    shop_info: "ShopInfo"

class ResShopPurchase(_Message):
    error: "Error"
    update: "AccountUpdate"

class ResSignupAccount(_Message):
    error: "Error"

class ResSignupCustomizedContest(_Message):
    error: "Error"
    state: int

class ResSimulationActivityTrain(_Message):
    error: "Error"
    result_type: int
    final_stats: _ScalarContainer[int]

class ResSimV2ActivityEndMatch(_Message):
    error: "Error"
    round: int
    is_end: bool
    record: "SimulationV2Record"
    total_score: int
    match_history: _MessageContainer["SimulationV2MatchRecord"]
    rewards: _MessageContainer["ResSimV2ActivityEndMatch.SimulationV2MatchReward"]
    effect_list: _MessageContainer["SimulationV2Effect"]
    ability: "SimulationV2Ability"

    class SimulationV2MatchReward(_Message):
        type: int
        params: _ScalarContainer[int]

class ResSimV2ActivityFetchInfo(_Message):
    error: "Error"
    data: "SimulationV2Data"

class ResSimV2ActivitySelectEvent(_Message):
    error: "Error"
    event: "SimulationV2Event"
    ability: "SimulationV2Ability"
    match: "SimulationV2Match"
    effect_list: _MessageContainer["SimulationV2Effect"]
    round: int
    is_end: bool
    result_id: int
    record: "SimulationV2Record"
    effected_buff_list: _ScalarContainer[int]

class ResSimV2ActivityStartMatch(_Message):
    error: "Error"
    event: "SimulationV2Event"
    match: "SimulationV2Match"
    effect_list: _MessageContainer["SimulationV2Effect"]
    is_match_end: bool

class ResSimV2ActivityStartSeason(_Message):
    error: "Error"
    season: "SimulationV2SeasonData"

class ResSimV2ActivityTrain(_Message):
    error: "Error"
    event: "SimulationV2Event"
    ability: "SimulationV2Ability"
    round: int
    effect_list: _MessageContainer["SimulationV2Effect"]
    train_result: int
    is_end: bool
    record: "SimulationV2Record"

class ResSnowballActivityFinishBattle(_Message):
    error: "Error"
    changes: "ActivitySnowballValueChanges"

class ResSnowballActivityReceiveReward(_Message):
    error: "Error"
    changes: "ActivitySnowballValueChanges"
    rewards: _MessageContainer["ExecuteReward"]

class ResSnowballActivityStartBattle(_Message):
    error: "Error"
    random_seed: int
    boss_action: _MessageContainer["SnowballActivityBossAction"]
    battle_id: str
    player_state: _MessageContainer["ActivitySnowballPlayerState"]
    random_seq: _ScalarContainer[int]

class ResSnowballActivityUpgrade(_Message):
    error: "Error"
    changes: "ActivitySnowballValueChanges"

class ResStartSimulationActivityGame(_Message):
    error: "Error"
    records: _MessageContainer["ActivitySimulationGameRecord"]

class ResStoryActivityUnlockEndingAndReceive(_Message):
    error: "Error"
    ending_reward: _MessageContainer["ExecuteReward"]
    finish_reward: _MessageContainer["ExecuteReward"]
    all_finish_reward: _MessageContainer["ExecuteReward"]

class ResStoryReward(_Message):
    error: "Error"
    reward_items: _MessageContainer["ExecuteReward"]

class ResTitleList(_Message):
    error: "Error"
    title_list: _ScalarContainer[int]

class ResUpgradeActivityLevel(_Message):
    error: "Error"
    rewards: _MessageContainer["ExecuteReward"]

class ResUpgradeChallenge(_Message):
    error: "Error"
    task_progress: _MessageContainer["TaskProgress"]
    refresh_count: int
    level: int
    match_count: int
    ticket_id: int

class ResUpgradeCharacter(_Message):
    error: "Error"
    character: "Character"

class ResUseGiftCode(_Message):
    error: "Error"
    rewards: _MessageContainer["RewardSlot"]

class ResUseSpecialGiftCode(_Message):
    error: "Error"
    rewards: _MessageContainer["ExecuteReward"]

class ResVerfiyCodeForSecure(_Message):
    error: "Error"
    secure_token: str

class ResVerificationIAPOrder(_Message):
    error: "Error"

class ResVipReward(_Message):
    error: "Error"
    gained_vip_levels: _ScalarContainer[int]

class ResVoteActivity(_Message):
    error: "Error"
    vote_records: _MessageContainer["VoteData"]

class ResYostarDeleteAccount(_Message):
    error: "Error"
    notify_url: str

class SNSBlog(_Message):
    id: int
    read_time: int

class SNSReply(_Message):
    id: int
    reply_time: int

class ReqHeartbeat(_Message):
    delay: int
    no_operation_counter: int
    platform: int
    network_quality: int

class ReqRequestConnection(_Message):
    type: int
    route_id: str
    timestamp: int
    platform: str

class ReqRequestRouteChange(_Message):
    before: str
    route_id: str
    type: int

class ResHeartbeat(_Message):
    error: "Error"

class ResRequestConnection(_Message):
    error: "Error"
    timestamp: int
    result: int

class ResRequestRouteChange(_Message):
    error: "Error"
    result: int

class ConfigTables(_Message):
    version: str
    header_hash: str
    schemas: _MessageContainer["TableSchema"]
    datas: _MessageContainer["SheetData"]

class Field(_Message):
    field_name: str
    array_length: int
    pb_type: str
    pb_index: int

class SheetData(_Message):
    table: str
    sheet: str
    data: _ScalarContainer[bytes]

class SheetMeta(_Message):
    category: str
    key: str

class SheetSchema(_Message):
    name: str
    meta: "SheetMeta"
    fields: _MessageContainer["Field"]

class TableSchema(_Message):
    name: str
    sheets: _MessageContainer["SheetSchema"]

class Sheet_AbMatch_ConsumeSeq(_Message):
    id: int
    match_count: int
    item_id: int
    item_count: int

class Sheet_AbMatch_MatchInfo(_Message):
    id: int
    ab_match_activity_id: int
    match_activity_id: int
    desktop_id_list: str
    consume_id: int
    buy_in_condition: str
    mail_template_id: int
    max_match_count: int
    reward_id: int
    point_id: int
    match_level: int
    priority: int

class Sheet_AbMatch_Point(_Message):
    id: int
    rank: int
    desktop_id_list: str
    point: int

class Sheet_AbMatch_RewardSeq(_Message):
    id: int
    point_lower: int
    point_upper: int
    reward: str
    chest_mark: int

class Sheet_Achievement_Achievement(_Message):
    id: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str
    rare: int
    locked: int
    group_id: int
    sort: int
    segment_id: int
    base_task: int
    reward: str
    hidden: int
    deprecated: int

class Sheet_Achievement_AchievementGroup(_Message):
    id: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    img: str
    reward: str
    percentage: int
    deprecated: int
    sort: int

class Sheet_Achievement_Badge(_Message):
    id: int
    base_task: int
    deprecated: int

class Sheet_Achievement_BadgeGroup(_Message):
    id: int
    badge_id: _ScalarContainer[int]
    name: int
    desc: int
    type: int
    img: str

class Sheet_Activity_Activity(_Message):
    id: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    type: str
    need_popout: int

class Sheet_Activity_ActivityBanner(_Message):
    id: int
    sort: int
    banner_type: int
    enter_icon: str
    banner_big: str
    banner_left: str
    banner_left_selected: str
    banner_left_icon: str
    time_remind: int

class Sheet_Activity_ActivityBuff(_Message):
    buff_id: int
    activity_id: int
    buff_level: int
    buff_type: int
    upgrade_resource_id: int
    upgrade_resource_count: int
    effect: int
    unlock_params: _ScalarContainer[int]
    effect_desc: int
    effect_desc_2: int
    limit_count: int
    limit_interval: int

class Sheet_Activity_ActivityDesktop(_Message):
    activity_id: int
    desktop_id: int
    interval: int
    interval_type: int

class Sheet_Activity_ActivityGuide(_Message):
    guide_id: int
    activity_id: int
    guide_location: int
    char_id: int
    char_str_id: int
    content_str_id: int

class Sheet_Activity_ActivityItem(_Message):
    activity_id: int
    item_list: str

class Sheet_Activity_ActivityRoom(_Message):
    activity_id: int
    sort: int
    str_name: str
    str_rule: str
    friend_room_id: int
    dora3_mode: int
    begin_open_mode: int
    muyu_mode: int
    xuezhan_mode: int
    huanzhang_mode: int
    chuanma_mode: int
    jiuchao_mode: int
    reveal_discard: int
    field_spell_mode: int
    zhanxing_mode: int
    tianming_mode: int
    yongchang_mode: int
    hunzhiyiji_mode: int
    wanxiangxiuluo_mode: int
    beishuizhizhan_mode: int

class Sheet_Activity_AmuletUpgrade(_Message):
    id: int
    level: int
    skill_point: int
    buff_id: int
    display_value: int

class Sheet_Activity_ArenaActivity(_Message):
    activity_id: int
    match_time: str
    ticket_time_limit: str
    ticket_item_id: int
    ticket_price: str
    desktop_id: int
    max_win_count: int
    max_lose_count: int
    reward_group: int
    daily_ticket_limit: int
    mail_template: int
    arena_reward_display_group: int
    level_limit: int

class Sheet_Activity_ArenaReward(_Message):
    group_id: int
    win_count: int
    reward: str

class Sheet_Activity_ArenaRewardDisplay(_Message):
    group_id: int
    win_count_min: int
    win_count_max: int
    reward_1: int
    reward_1_remark: str
    reward_2: int
    reward_2_remark: str
    reward_3: int
    reward_3_remark: str
    reward_4: int
    reward_4_remark: str

class Sheet_Activity_BuffCondition(_Message):
    ...

class Sheet_Activity_ChestReplaceUp(_Message):
    chest_id: int

class Sheet_Activity_ChestUp(_Message):
    activity_id: int
    chest_id: int
    title_str_id: int
    str_id: str
    chara_str_id: int
    item_str_id: int
    img: str
    title_img: str
    title_img_2: str
    typeset: int
    enter_animation: str
    special_effect_front: str
    special_effect_back: str
    special_audio: int
    up_items_type: int
    up_items: _ScalarContainer[int]

class Sheet_Activity_ChooseUpActivity(_Message):
    activity_id: int
    replace_id: int
    base_chest_id: _ScalarContainer[int]
    choose_type: _ScalarContainer[str]
    sort: int
    title_str_id: int
    str_id: str
    chara_str_id: int
    item_str_id: int
    img: str
    title_img: str
    title_img_2: str
    typeset: int
    enter_animation: str
    special_effect_front: str
    special_effect_back: str
    special_audio: int
    up_items_type: int
    up_items: _ScalarContainer[int]

class Sheet_Activity_ChooseUpReplace(_Message):
    id: int
    chest_id: _ScalarContainer[int]

class Sheet_Activity_CombiningActivityInfo(_Message):
    activity_id: int
    craft_bin: _ScalarContainer[int]
    craft_bin_price: _ScalarContainer[str]
    craft_bin_unlock: _ScalarContainer[int]
    point_item: int
    bonus_daily_limit: int
    multi_order_rate: int
    one_coin_num: int
    coin_num_max: int

class Sheet_Activity_CombiningCraft(_Message):
    id: int
    activity_id: int
    group: int
    recycling_price: str
    level: int
    upgrade_craft_id: int
    order_price: str
    if_bonus: int
    img_name: str
    craft_name: int
    craft_desc: int

class Sheet_Activity_CombiningCraftPool(_Message):
    bin_id: int
    craft_id: int

class Sheet_Activity_CombiningCustomer(_Message):
    customer_id: int
    activity_id: int
    order_type: int
    customer_location: int
    customer_skin: str
    customer_loading: int
    complete_sound: str

class Sheet_Activity_CombiningMap(_Message):
    activity_id: int
    point_item_id: int
    point_item_count: int
    workbench_count: int

class Sheet_Activity_CombiningOrder(_Message):
    ...

class Sheet_Activity_DailySign(_Message):
    activity_id: int
    reward_id: int
    reward_count: int
    day: int

class Sheet_Activity_Exchange(_Message):
    id: int
    activity_id: int
    reward_id: int
    reward_count: int
    consume_id: int
    consume_count: int
    exchange_limit: int
    item_limit_id: int
    item_limit_count: int
    unlock_day: str

class Sheet_Activity_FeedActivityInfo(_Message):
    activity_id: int
    max_feed_count: int
    feed_reward_id: int
    friend_send_limit: int
    friend_recv_limit: int
    food_item_id: _ScalarContainer[int]

class Sheet_Activity_FeedActivityReward(_Message):
    id: int
    count: int
    reward: str
    img_stage: int

class Sheet_Activity_FestivalActivity(_Message):
    activity_id: int
    funds_id: int
    proposal_id: int
    proposal_consume: int
    daily_buy_limit: int
    arrow_amount: int
    max_amount: int
    max_proposal_pos: int

class Sheet_Activity_FestivalEnding(_Message):
    group_id: int
    ending_id: int
    ending_type: int
    weight: int
    item_plus: str
    item_minus: str
    funds: int
    ending_text: int

class Sheet_Activity_FestivalEvent(_Message):
    activity_id: int
    event_id: int
    position: int
    unlock_level: int
    ending_group: _ScalarContainer[int]
    event_title: int
    client_name: int
    client_icon: str
    event_text: int
    option_text_a: int
    option_text_b: int

class Sheet_Activity_FestivalLevel(_Message):
    activity_id: int
    level: int
    level_name: int
    level_require: str
    level_res: str
    unlock_event_count: int

class Sheet_Activity_FestivalProposal(_Message):
    activity_id: int
    proposal_id: int
    unlock_level: int
    ending_group: _ScalarContainer[int]
    client_name: int
    client_icon: str
    proposal_text: int
    option_text_a: int
    option_text_b: int

class Sheet_Activity_FlipInfo(_Message):
    id: int
    flip_count: int
    init_task_list: str
    start_time: str
    end_time: str

class Sheet_Activity_FlipTask(_Message):
    id: int
    activity_id: int
    base_task_id: int
    reward: str
    matrix_x: int
    matrix_y: int
    is_reward: int

class Sheet_Activity_FriendGiftActivity(_Message):
    activity_id: int
    friend_send_limit: int
    friend_send_consume: int
    friend_recv_limit: int
    extra_gift: int
    gift_item_id: _ScalarContainer[int]

class Sheet_Activity_GachaActivityInfo(_Message):
    activity_id: int
    gacha_pool: int
    gacha_control: int
    sp_trigger_times: int
    sp_rewards: str
    consume: str

class Sheet_Activity_GachaControl(_Message):
    ...

class Sheet_Activity_GachaPool(_Message):
    pool_id: int
    reward_id: int
    count: int
    rare: int
    item: str

class Sheet_Activity_GamePoint(_Message):
    id: int
    activity_id: int
    point_id: int
    point: int
    res_id: int
    res_count: int
    unlock_day: int
    node_mark: int
    image_mark: int

class Sheet_Activity_GamePointFilter(_Message):
    id: int
    has_robot: str
    category: str
    room: str
    mode: str
    point_coe: int

class Sheet_Activity_GamePointInfo(_Message):
    activity_id: int
    filter_id: int
    reward_mail_template: int
    max_point_limit_day: int
    should_rank: int

class Sheet_Activity_GamePointRank(_Message):
    activity_id: int
    rank_rate_lower: int
    rank_rate_upper: int
    reward: str

class Sheet_Activity_GameTask(_Message):
    id: int
    activity_id: int
    base_task_id: int
    reward_id: int
    reward_count: int
    hidden_reward: str
    limit_id: int
    deprecated: int

class Sheet_Activity_IslandActivity(_Message):
    activity_id: int
    food_id: int
    currency_id: int
    food_consume: int
    sell_discount: int
    guide_bottle_price: int

class Sheet_Activity_IslandBag(_Message):
    activity_id: int
    bag_id: int
    bag_name: int
    bag_desc: int
    bag_icon_locked: str
    bag_icon_unlocked: str
    matrix: str
    max_matrix: str
    unlock_consume: str
    initial: int
    unlock_task_id: int

class Sheet_Activity_IslandGoods(_Message):
    activity_id: int
    goods_id: int
    goods_name: int
    matrix: str
    price: int
    goods_res: str
    icon: str

class Sheet_Activity_IslandMap(_Message):
    activity_id: int
    zone_id: int
    zone_name: int
    zone_icon_unlocked: str
    currency_amount: int
    initial: int
    distance: _ScalarContainer[int]
    route: _ScalarContainer[str]
    unlock_task_id: int

class Sheet_Activity_IslandNews(_Message):
    activity_id: int
    day: int
    show_day: int
    news_date: int
    news_week: int
    zone: int
    news_desc: int
    goods_id: int
    effect: int

class Sheet_Activity_IslandShop(_Message):
    activity_id: int
    day: int
    zone_id: int
    goods_id: int
    count: int
    discount: int

class Sheet_Activity_LiverEventInfo(_Message):
    activity_id: int
    follower_amount: int
    daily_follower_plus: int
    intro_text: int
    text_max_amount: int
    text_create_timer: str
    text_create_weight: str
    rolltext_speed: int
    gift_weight: str
    rolltext_gift_time: str
    key_item_id: int
    face_time_block: str
    face_weight: str

class Sheet_Activity_LiverTextInfo(_Message):
    activity_id: int
    type: int
    chara_id: int
    mob_str_id: int
    normal_text: str
    gift_text: str

class Sheet_Activity_MineActivity(_Message):
    activity_id: int
    reward_group: int
    cost_item: str
    map_size_x: int
    map_size_y: int

class Sheet_Activity_MineReward(_Message):
    group_id: int
    reward_id: int
    reward: str
    type: int
    x: int
    y: int

class Sheet_Activity_PeriodTask(_Message):
    id: int
    activity_id: int
    base_task_id: int
    reward: str
    interval: int
    progress_limit: int
    progress_limit_interval: int
    reward_limit_day: int
    accessible_days: str
    unlock_day: int
    deprecated: int
    node_mark: int
    omit_mail_reward: int

class Sheet_Activity_ProgressReward(_Message):
    activity_id: int
    progress: int
    reward: str

class Sheet_Activity_RandomTaskInfo(_Message):
    activity_id: int
    pool_id: _ScalarContainer[int]

class Sheet_Activity_RandomTaskPool(_Message):
    pool_id: int
    task_id: int
    activity_id: int
    base_task_id: int
    reward_id: int
    reward_count: int
    weight: int
    hidden_reward: str
    limit_id: int

class Sheet_Activity_Rank(_Message):
    activity_id: int
    leaderboard_id: int
    rank_reward_id: int
    require_point: int

class Sheet_Activity_RankReward(_Message):
    id: int
    lower_rank_bound: int
    reward: str

class Sheet_Activity_RewardMail(_Message):
    activity_id: int
    mail_template_id: int

class Sheet_Activity_RichmanEvent(_Message):
    event_id: int
    activity_id: int
    event_type: int
    weight: int
    param: _ScalarContainer[int]

class Sheet_Activity_RichmanInfo(_Message):
    activity_id: int
    map_id: int
    map_distance: int
    chest_id: int
    consume_item_id: int
    special_item_id: int
    step_bank_save: int
    finish_bank_save: int
    finish_reward_seq: int
    step_exp: int
    finish_exp: int
    item_worth_pool: int
    min_avg_worth: int
    max_avg_worth: int
    chest_pool_seq: int

class Sheet_Activity_RichmanLevel(_Message):
    activity_id: int
    name: str
    id: int
    exp: int
    buff: int

class Sheet_Activity_RichmanMap(_Message):
    map_id: int
    location: int
    pos_x: int
    pos_y: int
    piece_face: int
    type: int
    param: int
    bonus_type: int
    worth: int

class Sheet_Activity_RichmanRewardSeq(_Message):
    id: int
    count: int
    reward: str

class Sheet_Activity_RpgActivity(_Message):
    activity_id: int
    base_hp: int
    base_atk: int
    base_dex: int
    base_luk: int
    ds_atk: int
    special_heal: int
    chain_atk: _ScalarContainer[int]
    monster_group: int
    sanma_debuff: int
    has_robot: int
    category: str
    mode: str
    room: str
    daily_limit: int

class Sheet_Activity_RpgMonsterGroup(_Message):
    group_id: int
    seq: int
    type: int
    hp: int
    atk: int
    reward: str
    season: int
    chapters: str
    imaget_path: str
    background: str
    name_str_id: int

class Sheet_Activity_RpgV2Activity(_Message):
    activity_id: int
    base_atk: int
    monster_group: int
    sanma_debuff: int
    special_debuff: int
    has_robot: int
    category: str
    mode: str
    room: str
    daily_limit: int
    mail_template_id: int

class Sheet_Activity_SegmentTask(_Message):
    id: int
    activity_id: int
    base_task_id: int
    max_finish_count: int
    reward: str
    interval: int

class Sheet_Activity_SimulationActivityInfo(_Message):
    activity_id: int
    stamina_item_id: int

class Sheet_Activity_SnsActivity(_Message):
    id: int
    disable: int
    pm: int
    period: int
    activity_id: int
    content_str_id: int
    parent_id: int
    char_id: int
    char_str_id: int
    reply_char_id: int
    reply_char_str_id: int
    choice_id: int
    like: int
    unlock_time: str
    unlock_item_id: int
    unlock_item_count: int
    content_image: _ScalarContainer[str]

class Sheet_Activity_SpotActivity(_Message):
    unique_id: int
    activity_id: int
    dep: int
    limit_day: int
    unlock_task_id: int
    unlock_task_activity_id: int
    spot_group: int
    unlock_spot_item: str
    content_path: str
    title: int
    subtitle_title: int
    unlock_item: str
    unlock_by_ending_id: int
    unlock_ending_id: _ScalarContainer[str]
    ending_id: _ScalarContainer[int]
    ending_res: str
    ending_id_dep: _ScalarContainer[int]
    reward: str

class Sheet_Activity_StoryActivity(_Message):
    activity_id: int
    story_id: int
    unlock_day: int
    unlock_item: str
    unlock_story: str
    unlock_ending: str
    unlock_consume: str
    finish_reward: str
    all_finish_reward: str
    content_path: str
    title: int
    subtitle_title: int

class Sheet_Activity_StoryEnding(_Message):
    story_id: int
    ending_id: int
    unlock_day: int
    unlock_item: str
    unlock_story: str
    unlock_ending: str
    unlock_consume: str
    reward: str

class Sheet_Activity_SummerStory(_Message):
    activity_id: int
    id: int
    story_name: int
    building: int
    building_name: int
    exchange_activity: int
    building_unlock: int
    story_unlock: str
    story_id: str
    story_desc: int
    show_character: str

class Sheet_Activity_SummerStoryReward(_Message):
    activity_id: int
    period_task_id: int
    building_icon: str
    click_notice: int

class Sheet_Activity_Task(_Message):
    id: int
    activity_id: int
    day: int
    base_task_id: int
    reward_id: int
    reward_count: int
    hidden_reward: str
    limit_id: int
    deprecated: int

class Sheet_Activity_TaskDisplay(_Message):
    activity_id: int
    day: int
    task_serial_number: int
    task_type: int
    period_task_id: int
    answer: int
    right_str: int
    wrong_str: int

class Sheet_Activity_UpgradeActivity(_Message):
    activity_id: int
    mail_id: int
    consume_item: str
    total_reward_id: int
    reward_id: _ScalarContainer[int]

class Sheet_Activity_UpgradeActivityDisplay(_Message):
    id: int
    level: int
    display: int

class Sheet_Activity_UpgradeActivityReward(_Message):
    id: int
    level: int
    reward: str
    unlock_day: int
    highlight: int

class Sheet_Activity_VillageActivityInfo(_Message):
    activity_id: int
    worker_item_id: int
    round_consume: str
    random_building: str
    food_item_id: int
    trip_consume: int
    trip_cold_down: int
    trip_round: int
    trip_reward: _ScalarContainer[str]
    stage_require: _ScalarContainer[str]

class Sheet_Activity_VillageBuilding(_Message):
    activity_id: int
    building_id: int
    initial: int
    building_name: int
    level: int
    next_level_id: int
    produce_item: str
    base_produce: str
    upgrade_item: str
    max_worker_count: int
    upgrade_reward: str
    building_stage: int
    worker_consume: int
    func: str
    args: _ScalarContainer[int]
    type: int

class Sheet_Activity_VillageTask(_Message):
    activity_id: int
    mission_id: int
    mission_str: int
    fruit_type: str
    consume: str
    reward: str
    unlock_day: int
    unlock_point: str
    if_loop: int

class Sheet_Activity_VoteActivity(_Message):
    id: int
    vote_item: int
    choice_id_list: str
    vote_end_time: str

class Sheet_Amulet_AmuletActivity(_Message):
    activity_id: int
    skill_item: int
    init_coin: int
    shop_count: int
    record_level: int
    book_unlock_level: int
    free_effect_goods_id: int
    shop_refresh_coin: int
    effect_max_count: int
    init_dora_indicator: int
    init_change_hand: int
    init_desktop_count: int
    init_open_desktop_count: int
    init_shupai_point: int
    init_zipai_point: int
    init_mount_count: int
    init_level: int
    init_tian_count: int
    init_badge_weight: _ScalarContainer[int]

class Sheet_Amulet_AmuletBadge(_Message):
    id: int
    deprecated: int
    coverable: int
    weight: int
    rarity: int
    volume: int
    badge_name: int
    badge_desc: int
    badge_image: str
    args: _ScalarContainer[int]

class Sheet_Amulet_AmuletBuff(_Message):
    id: int
    type: int
    deprecated: int
    common_weight: int
    ex_weight: int
    desc: int
    invalid_type: int
    args: _ScalarContainer[int]

class Sheet_Amulet_AmuletEffect(_Message):
    id: int
    book_enabled: int
    deprecated: int
    weight: int
    effect_group: int
    shop_badge: int
    duplicate_enabled: int
    upgrade: int
    rarity: int
    price: int
    sell_price: int
    name: int
    desc: int
    card_image: str
    card_remark: int
    init_param_view: _ScalarContainer[int]
    args: _ScalarContainer[int]
    tag_id: _ScalarContainer[int]

class Sheet_Amulet_AmuletEffectGroup(_Message):
    id: int
    merge_card: int

class Sheet_Amulet_AmuletFan(_Message):
    id: int
    val: int
    desc: int

class Sheet_Amulet_AmuletGames(_Message):
    activity_id: int
    level: int
    target_point: str
    reward_pack: str
    reward: int
    boss: int
    next_level: int
    round: int
    clear_mark: int
    level_group: int
    level_name: str
    guaranteed_goods: int
    level_amulet_pool: int

class Sheet_Amulet_AmuletGoods(_Message):
    id: int
    weight: int
    guaranteed: int
    pack_name: int
    pack_desc: int
    price: int
    rarity_weight: _ScalarContainer[int]
    badge_weight: _ScalarContainer[int]

class Sheet_Amulet_AmuletPool(_Message):
    level_amulet_pool_id: int
    amulet_id: int
    amulet_weight: int

class Sheet_Amulet_AmuletRewards(_Message):
    activity_id: int
    target_point: int
    reward_coin: int

class Sheet_Amulet_AmuletShopUpgrade(_Message):
    id: int
    level: int
    price: int
    display_value: int

class Sheet_Amulet_AmuletTag(_Message):
    tag_id: int
    tag_name: int
    tag_desc: int

class Sheet_Amulet_AmuletTask(_Message):
    id: int
    amulet_id: int
    activity_id: int
    base_task_id: int
    reward: str

class Sheet_Amulet_AmuletUpgrade(_Message):
    id: int
    level: int
    skill_point: int
    buff_id: int
    display_value: int

class Sheet_Animation_Animation(_Message):
    id: int
    name: str
    type: str
    lifetime: int
    speed: float
    keypoint: _ScalarContainer[int]

class Sheet_Audio_Audio(_Message):
    id: int
    path: str
    time_length: float
    type: str

class Sheet_Audio_Bgm(_Message):
    id: int
    auto_hide: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    path: str
    time_length: float
    type: str
    unlock_desc_chs: str
    unlock_desc_chs_t: str
    unlock_desc_jp: str
    unlock_desc_en: str
    unlock_desc_kr: str
    unlock_item: int

class Sheet_Character_Cutin(_Message):
    skinid: int
    cutin_name: str
    effect: str
    atlas: str
    char_x: int
    char_y: int
    char_width: int
    char_height: int

class Sheet_Character_Emoji(_Message):
    charid: int
    sub_id: int
    unlock_desc_chs: str
    unlock_desc_chs_t: str
    unlock_desc_jp: str
    unlock_desc_en: str
    unlock_desc_kr: str
    type: int
    view: str
    audio: int
    after_unlock_desc_chs: str
    after_unlock_desc_chs_t: str
    after_unlock_desc_jp: str
    after_unlock_desc_en: str
    after_unlock_desc_kr: str
    unlock_type: int
    unlock_param: _ScalarContainer[int]

class Sheet_Character_Skin(_Message):
    skinid: int
    spine_layers: int
    effects: _ScalarContainer[str]
    audio_celebrate: str
    audio_celebrate_idle: str
    audio_idle: str
    audio_greeting: str
    audio_click: str
    audio_click2: str
    celebrate_delay: int

class Sheet_Chest_Chest(_Message):
    id: int
    type: int
    name_chs: str
    name_jp: str
    name_en: str
    desc_chs: str
    desc_jp: str
    desc_en: str
    desc_kr: str
    img: str
    gift: int
    currency: int
    price: int
    price10: int
    ticket_id: int
    ticket_10_id: int
    faith_id: int
    zone: int
    sort: int

class Sheet_Chest_ChestShop(_Message):
    id: int
    chest_id: int
    icon: str
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    item_id: int
    price: int
    need_amount: int
    check_activity: int
    launch_time: str
    remove_limit_mark: int
    sort: int

class Sheet_Chest_ItemPool(_Message):
    ...

class Sheet_Chest_ItemPrice(_Message):
    ...

class Sheet_Chest_Pool(_Message):
    ...

class Sheet_Chest_PoolSeq(_Message):
    ...

class Sheet_Chest_Preview(_Message):
    chest_id: int
    item_id: int
    type: str
    check_activity: int

class Sheet_Chest_ReplacePool(_Message):
    id: int
    resource_id: int
    is_replace: int
    add_count: int

class Sheet_Chest_ReplaceUp(_Message):
    id: int
    replace_pool_id: int
    count: int
    activity_id: int
    count_id: int
    type: int

class Sheet_Chest_Up(_Message):
    ...

class Sheet_Compose_Characompose(_Message):
    id: int
    item_id: int
    item_num: int
    chara_id: int

class Sheet_Contest_Contest(_Message):
    id: str
    int_value: int

class Sheet_Desktop_Chest(_Message):
    id: int
    exp_step: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    icon: str
    reward_pool: int
    select_count: int
    repeated: int

class Sheet_Desktop_FieldSpell(_Message):
    field: int
    id: int
    cardname: str
    sord_card_id: int

class Sheet_Desktop_FriendRoom(_Message):
    id: int
    pre_rule: str
    sort: int
    str_name: str
    str_rule: str
    set_jushu: int
    rule_images: _ScalarContainer[str]

class Sheet_Desktop_Matchmode(_Message):
    id: int
    is_open: int
    match_group: int
    type: int
    activity_id: int
    open_guyi: int
    dora3_mode: int
    begin_open_mode: int
    muyu_mode: int
    xuezhan_mode: int
    chuanma_mode: int
    huanzhang_mode: int
    jiuchao_mode: int
    reveal_discard: int
    field_spell_mode: int
    zhanxing_mode: int
    tianming_mode: int
    yongchang_mode: int
    hunzhiyiji_mode: int
    wanxiangxiuluo_mode: int
    beishuizhizhan_mode: int
    room: int
    mode: int
    can_sumup: int
    room_name_chs: str
    room_name_chs_t: str
    room_name_jp: str
    room_name_en: str
    room_name_kr: str
    str_rule: str
    interval_image: str
    rule_images: _ScalarContainer[str]
    glimit_floor: int
    glimit_ceil: int
    gcarry: int
    exchange_rate: int
    levelpoint1: int
    levelpoint2: int
    levelpoint3: int
    levelpoint4: int
    fish_point: int
    init_point: int
    back_point: int
    count_point: int
    buchang: _ScalarContainer[int]
    level_limit: int
    level_limit_ceil: int
    tip: int
    friendship: int
    chest_id: int
    chest_exp_add: _ScalarContainer[int]
    level_match: int
    level_match_range: int
    level_match_max: int

class Sheet_Desktop_Settings(_Message):
    key: str
    int_value: int

class Sheet_Desktop_TourPresetRule(_Message):
    id: int
    preset_rule: int
    params: _ScalarContainer[int]

class Sheet_Events_BaseTask(_Message):
    id: int
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str
    type: int
    target: int
    param: _ScalarContainer[str]

class Sheet_Events_Dailyevent(_Message):
    id: int
    reward_type: int
    reward_num: int
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str
    active_type: int
    type: int
    target: int
    param: _ScalarContainer[str]
    level_limit: str

class Sheet_Events_Soscoin(_Message):
    id: int
    level_limit: int
    level3_limit: int
    gold_limit: int
    gold_num: int
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str

class Sheet_Exchange_Exchange(_Message):
    id: int
    source_currency: int
    source_value: int
    target_currency: int
    target_value: int
    icon: str
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str

class Sheet_Exchange_Fushiquanexchange(_Message):
    id: int
    source_currency: int
    source_value: int
    target_currency: int
    target_value: int
    icon: str
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str

class Sheet_Exchange_Searchexchange(_Message):
    id: int
    source_currency: int
    source_value: int
    target_currency: int
    target_value: int
    icon: str
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kor: str

class Sheet_Fandesc_Fandesc(_Message):
    id: int
    tag: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str
    desc2_chs: str
    desc2_jp: str
    desc2_en: str
    desc2_chs_t: str
    desc2_kr: str
    case: str
    show: int
    mode: int

class Sheet_Fan_Fan(_Message):
    id: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    xuanshang: int
    yiman: int
    fan_menqing: int
    fan_fulu: int
    show_index: int
    sound: str
    is_guyi: int
    rarity: int
    show_range_1: int
    show_range_2: str
    merge_id: int
    mark: int

class Sheet_GameLive_SelectFilters(_Message):
    id: int
    category: int
    mode_id: int
    mode: int
    tournament_id: int
    open: int
    initial: int
    name1_chs: str
    name1_chs_t: str
    name1_jp: str
    name1_en: str
    name1_kr: str
    name2_chs: str
    name2_chs_t: str
    name2_jp: str
    name2_en: str
    name2_kr: str

class Sheet_Global_Global(_Message):
    id: int
    args: str

class Sheet_Info_Error(_Message):
    id: int
    chs: str
    chs_t: str
    jp: str
    en: str
    kr: str

class Sheet_Info_Forbidden(_Message):
    word: str
    type_chs: int
    near_chs: int
    chs: int
    type_us: int
    near_us: int
    us: int
    type_jp: int
    near_jp: int
    jp: int

class Sheet_Info_Near(_Message):
    word1: str
    word2: str
    word3: str
    word4: str
    word5: str

class Sheet_Info_Translate(_Message):
    original: str
    chs: str
    chs_t: str
    jp: str
    en: str
    kr: str

class Sheet_ItemDefinition_Character(_Message):
    id: int
    sort: int
    launch_time: str
    name_chs: str
    name_chs2: str
    name_chs_t: str
    name_chs_t2: str
    name_jp: str
    name_jp2: str
    name_en: str
    name_kr: str
    open: int
    init_skin: int
    full_fetter_skin: int
    hand: int
    favorite: int
    star_5_material: str
    star_5_cost: int
    can_marry: int
    exchange_item_id: int
    exchange_item_num: int
    emo: str
    sound: int
    sound_volume: float
    sex: int
    desc_stature_chs: str
    desc_stature_chs_t: str
    desc_stature_jp: str
    desc_stature_en: str
    desc_stature_kr: str
    desc_birth_chs: str
    desc_birth_chs_t: str
    desc_birth_jp: str
    desc_birth_en: str
    desc_birth_kr: str
    desc_age_chs: str
    desc_age_chs_t: str
    desc_age_jp: str
    desc_age_en: str
    desc_age_kr: str
    desc_bloodtype_chs: str
    desc_bloodtype_chs_t: str
    desc_bloodtype_jp: str
    desc_bloodtype_en: str
    desc_bloodtype_kr: str
    desc_cv_chs: str
    desc_cv_chs_t: str
    desc_cv_jp: str
    desc_cv_en: str
    desc_cv_kr: str
    desc_hobby_chs: str
    desc_hobby_chs_t: str
    desc_hobby_jp: str
    desc_hobby_en: str
    desc_hobby_kr: str
    desc_chs: str
    desc_item_chs: str
    desc_chs_t: str
    desc_item_chs_t: str
    desc_jp: str
    desc_item_jp: str
    desc_en: str
    desc_item_en: str
    desc_kr: str
    desc_item_kr: str
    collaboration: int
    region_limit: int
    skin_lib: _ScalarContainer[int]
    ur: int
    ur_ron: int
    ur_liqi: int
    ur_cutin: str
    limited: int
    treasure_sp: int
    blink: int

class Sheet_ItemDefinition_Currency(_Message):
    id: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str
    icon: str
    icon_jpg: str

class Sheet_ItemDefinition_FakeRandomPool(_Message):
    id: int
    stage_count: _ScalarContainer[int]
    stage_weight: _ScalarContainer[int]

class Sheet_ItemDefinition_FunctionItem(_Message):
    id: int
    type: int
    args: _ScalarContainer[int]
    name: int
    desc_func: int
    desc: int
    icon: str
    icon_transparent: str

class Sheet_ItemDefinition_Item(_Message):
    id: int
    sort: int
    name_chs: str
    name_chs_t: str
    name_chs_t2: str
    name_jp: str
    name_en: str
    name_kr: str
    desc_func_chs: str
    desc_chs: str
    desc_func_chs_t: str
    desc_chs_t: str
    desc_chs_t2: str
    desc_func_jp: str
    desc_jp: str
    desc_func_en: str
    desc_en: str
    desc_func_kr: str
    desc_kr: str
    icon: str
    icon_transparent: str
    category: int
    type: int
    is_unique: int
    max_stack: int
    access: str
    accessinfo: int
    func: str
    iargs: _ScalarContainer[int]
    sargs: _ScalarContainer[str]
    can_sell: int
    sell_reward_id: int
    sell_reward_count: int
    item_expire: str
    expire_desc_chs: str
    expire_desc_chs_t: str
    expire_desc_jp: str
    expire_desc_en: str
    expire_desc_kr: str
    region_limit: int
    cross_view: int
    database_cache: int

class Sheet_ItemDefinition_ItemManualPool(_Message):
    id: int
    res_id: int
    res_count: int

class Sheet_ItemDefinition_ItemPackage(_Message):
    id: int
    res_id: int
    res_count: int

class Sheet_ItemDefinition_ItemRecovery(_Message):
    ...

class Sheet_ItemDefinition_LoadingImage(_Message):
    id: int
    img_path: str
    thumb_path: str
    sort: int
    unlock_items: _ScalarContainer[int]
    args: _ScalarContainer[int]

class Sheet_ItemDefinition_Skin(_Message):
    id: int
    type: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_jp2: str
    desc_en: str
    desc_kr: str
    character_id: int
    lock_tips_chs: str
    lock_tips_chs_t: str
    lock_tips_jp: str
    lock_tips_en: str
    lock_tips_kr: str
    path: str
    exchange_item_id: int
    exchange_item_num: int
    direction: int
    no_reverse: int
    lock_reverse: int
    offset_x: int
    offset_y: int
    spot_scale: str
    effective_time: str
    lobby_offset: str
    liaoshe_offset: str
    shop_offset: str
    win_offset: str
    gameend_offset: str
    starup_offset: str
    treasure_offset: str
    ck_full_0_offset: str
    ck_full_1_offset: str
    ck_full_2_offset: str
    ck_full_3_offset: str
    ck_full_single_offset: str
    ck_half_0_offset: str
    ck_half_1_offset: str
    ck_half_2_offset: str
    ck_half_3_offset: str
    ck_half_single_offset: str
    smallhead_x: int
    smallhead_y: int
    smallhead_width: int
    full_x: int
    full_y: int
    full_width: int
    full_height: int
    half_x: int
    half_y: int
    half_width: int
    half_height: int
    spine_type: int
    spine_width: int
    spine_height: int
    pivot_x: int
    pivot_y: int
    idle: int
    greeting: int
    celebrate: int
    click: int
    greeting_init: int
    click2: int
    celebrate_idle: int
    illust_data: str

class Sheet_ItemDefinition_SourceLimit(_Message):
    id: int
    item_id: int
    item_limit: int

class Sheet_ItemDefinition_Title(_Message):
    id: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str
    icon: str
    icon_item: str
    priority: int
    unlock_type: int
    unlock_param: _ScalarContainer[int]
    cross_view: int

class Sheet_ItemDefinition_View(_Message):
    id: int
    res_name: str
    audio_id: int
    character_id: int
    sargs: _ScalarContainer[str]
    old_effect_mark: int
    new_hand: int

class Sheet_Leaderboard_Leaderboard(_Message):
    id: int
    start_time: str
    end_time: str
    refresh_cd: int
    max_count: int
    show_list: str

class Sheet_LevelDefinition_Character(_Message):
    level: int
    character_id: int
    exp: int
    reward: str
    unlock_says: int
    unlock_desc_chs: str
    unlock_desc_chs_t: str
    unlock_desc_jp: str
    unlock_desc_en: str
    unlock_desc_kr: str

class Sheet_LevelDefinition_LevelDefinition(_Message):
    id: int
    type: int
    primary_level: int
    secondary_level: int
    init_point: int
    end_point: int
    primary_icon: str
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    full_name_chs: str
    full_name_chs_t: str
    full_name_jp: str
    full_name_en: str
    full_name_kr: str
    can_degrade: int
    can_upgrade: int
    can_getpoint: int
    rankpt1: int
    rankpt2: int
    top_rank_id: int

class Sheet_LevelDefinition_TopRank(_Message):
    id: int
    rank_pt: _ScalarContainer[int]
    top_rank_pt: _ScalarContainer[int]
    mode: int

class Sheet_LevelDefinition_Trail(_Message):
    id: int
    init_level: int
    end_level: int
    trail_icon: int
    trail_fire: int

class Sheet_Mall_ChannelConfig(_Message):
    id: int
    currency_platforms: str
    free_jade_ids: str
    paid_jade_ids: str
    free_voucher_ids: str
    paid_voucher_ids: str
    goods_id: int
    shelves_id: str
    name: str

class Sheet_Mall_Goods(_Message):
    id: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    desc: str
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str
    icon: str
    resource_id: int
    resource_count: int
    vip_exp: int
    cny: int
    price: str
    first_desc_chs: str
    first_desc_chs_t: str
    first_desc_jp: str
    first_desc_en: str
    first_desc_kr: str
    first_extend_add: int
    normal_desc_chs: str
    normal_desc_chs_t: str
    normal_desc_jp: str
    normal_desc_en: str
    normal_desc_kr: str
    normal_extend_add: int
    type: int

class Sheet_Mall_GoodsShelves(_Message):
    id: str
    goods_id: int
    currency_code: str
    currency_price: int
    price: str
    is_monthcard: int

class Sheet_Mall_MonthTicket(_Message):
    id: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    resource_id: int
    resource_count: int
    vip_exp: int
    effective_time: int
    icon: str
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str
    desc_detail_chs: str
    desc_detail_chs_t: str
    desc_detail_jp: str
    desc_detail_en: str
    desc_detail_kr: str
    desc_detail2_chs: str
    desc_detail2_chs_t: str
    desc_detail2_jp: str
    desc_detail2_en: str
    desc_detail2_kr: str

class Sheet_Mall_MonthTicketInfo(_Message):
    id: int

class Sheet_Mall_Product(_Message):
    payment_platform: int
    goods_id: int
    product_type: int
    product_id: str
    currency_code: str
    currency_price: int
    actual_code: str
    actual_price: int
    brief_desc: str
    detail_desc: str

class Sheet_Mall_ZoneParams(_Message):
    zone_id: str
    key: str
    string_value: str

class Sheet_MatchShilian_Shilian(_Message):
    id: int
    name: str
    ticket_id: int
    currency_id: int
    currency_count: int
    mode: int
    mode1: int
    mode2: int
    init_point: int
    back_point: int

class Sheet_MatchShilian_ShilianReward(_Message):
    id: int
    reward_id: int
    reward_count: int

class Sheet_MatchShilian_ShilianTime(_Message):
    id: int
    start: str
    end: str

class Sheet_MiscFunction_DailySignIn(_Message):
    id: int
    reward_id: int
    reward_count: int

class Sheet_OutfitConfig_EffectLiqi(_Message):
    id: int

class Sheet_OutfitConfig_Hand(_Message):
    id: int

class Sheet_OutfitConfig_Headframe(_Message):
    id: int

class Sheet_OutfitConfig_Liqi(_Message):
    id: int

class Sheet_OutfitConfig_Mjp(_Message):
    id: int

class Sheet_OutfitConfig_Mjpface(_Message):
    id: int

class Sheet_OutfitConfig_Mpzs(_Message):
    id: int

class Sheet_OutfitConfig_Ron(_Message):
    id: int
    is_fullscreen: int
    queue_change_delay: int

class Sheet_OutfitConfig_Tablecloth(_Message):
    id: int

class Sheet_RankIntroduce_Rank(_Message):
    id: int
    info: _ScalarContainer[str]

class Sheet_RankIntroduce_Rank3(_Message):
    id: int
    info: _ScalarContainer[str]

class Sheet_Season_LevelTicket(_Message):
    id: int
    level: int
    game_count: int
    weight: int
    task: _ScalarContainer[int]
    reward: str

class Sheet_Season_LevelTicketPool(_Message):
    pool_id: int
    level_lower: int
    level_upper: int
    ticket_level: int

class Sheet_Season_Season(_Message):
    id: int
    start_time: str
    end_time: str
    disappear_time: str
    match_mode: int
    level_ticket_pool: int
    ticket_retry: int
    point_item_id: int
    point_consume: int
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str
    desktop_type: int

class Sheet_Season_SeasonReward(_Message):
    season_id: int
    rank_lower: int
    rank_upper: int
    rewards: str

class Sheet_Season_TicketRetry(_Message):
    group_id: int
    count: int
    cost: int

class Sheet_Shops_Goods(_Message):
    id: int
    category: int
    category_goods: int
    icon: str
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str
    item_id: int
    price: str
    show_original_price: str
    need_amount: int
    buy_limit: int
    show_has: int
    sort: int
    discount: int
    sell_activity: int
    launch_time: str
    func: str
    discount_activity: int
    zone: str

class Sheet_Shops_GoodsPackage(_Message):
    id: int
    good_id: int
    good_count: int

class Sheet_Shops_IntervalRefreshGoods(_Message):
    group_id: int
    goods_id: int
    interval: int
    interval_type: int

class Sheet_Shops_ItemPackage(_Message):
    id: int
    item_info: str

class Sheet_Shops_ZhpGoods(_Message):
    id: int
    icon: str
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    item_id: int
    name_kr: str
    buy_limit: int
    currency: int
    price: int
    need_amount: int
    show_has: int

class Sheet_Shops_ZhpRefreshGroup(_Message):
    ...

class Sheet_Shops_ZhpRefreshPrice(_Message):
    id: int
    refresh_price: int

class Sheet_Simulation_SimV2Buff(_Message):
    buff_id: int
    buff_result_desc: int
    buff_desc: int
    type: int
    match_effect: int
    param: _ScalarContainer[str]

class Sheet_Simulation_SimV2Character(_Message):
    activity_id: int
    id: int
    luk: int
    tec: int
    ins: int
    int: int
    res: int
    leaderboard_score: int
    show_round: str

class Sheet_Simulation_SimV2Effect(_Message):
    effect_id: int
    luk: int
    tec: int
    ins: int
    int: int
    res: int
    effect_title: int
    effect_desc: int

class Sheet_Simulation_SimV2Event(_Message):
    event_group_id: int
    event_id: int
    event_title: int
    event_desc: int
    type: int
    cd_round: int
    trigger_rate: int
    trigger_sort: int
    trigger: _ScalarContainer[int]

class Sheet_Simulation_SimV2Info(_Message):
    activity_id: int
    player_chara_id: int
    event_group_id: int
    train_result_fail: int
    train_result_normal: int
    train_result_great: int
    train_cap: int
    find_ting_adj: int
    shunweima_2: int
    shunweima_3: int
    shunweima_4: int
    match_event_cd: int
    show_arrow_buff: str
    add_sub_buff: str
    attribute_add_buff: str
    arrow_amount_12001: int
    arrow_amount_12002: int
    arrow_amount_12004: int
    arrow_amount_12005: int
    arrow_amount_12014: int

class Sheet_Simulation_SimV2Reward(_Message):
    activity_id: int
    rank: int
    ability: int
    random_effect: int

class Sheet_Simulation_SimV2Roll(_Message):
    event_group_id: int
    name: int
    value: int
    weight: int

class Sheet_Simulation_SimV2Round(_Message):
    activity_id: int
    round_id: int
    round_type: int

class Sheet_Simulation_SimV2Selection(_Message):
    event_id: int
    selection_id: int
    selection_desc: int
    type: int
    check: _ScalarContainer[str]
    args: _ScalarContainer[int]

class Sheet_Simulation_SimV2SelectionResult(_Message):
    selection_id: int
    selection_result_id: int
    selection_result_type: int
    initial_weight: int
    luk: int
    tec: int
    ins: int
    int: int
    res: int
    effect: _ScalarContainer[int]
    buff: _ScalarContainer[int]

class Sheet_Simulation_SimV2Story(_Message):
    activity_id: int
    story_id: int
    trigger_type: int
    weight: int
    str_id: int
    args: _ScalarContainer[int]

class Sheet_Simulation_SimV2Trigger(_Message):
    trigger_id: int
    type: int
    param: _ScalarContainer[str]

class Sheet_Simulation_SimV2Upgrade(_Message):
    activity_id: int
    skill_point: int
    limit: int
    item_id: int

class Sheet_Spot_AudioSpot(_Message):
    id: int
    path: str
    time_length: float
    str: str
    type: int

class Sheet_Spot_CharacterSpot(_Message):
    id: int
    sort: int
    name_chs: str
    name_chs2: str
    name_chs_t: str
    name_chs_t2: str
    name_jp: str
    name_jp2: str
    name_en: str
    name_kr: str
    open: int
    init_skin: int
    full_fetter_skin: int
    hand: int
    favorite: int
    star_5_material: str
    star_5_cost: int
    can_marry: int
    exchange_item_id: int
    exchange_item_num: int
    emo: str
    sound: int
    sound_volume: float
    sex: int
    desc_stature_chs: str
    desc_stature_chs_t: str
    desc_stature_jp: str
    desc_stature_en: str
    desc_stature_kr: str
    desc_birth_chs: str
    desc_birth_chs_t: str
    desc_birth_jp: str
    desc_birth_en: str
    desc_birth_kr: str
    desc_age_chs: str
    desc_age_chs_t: str
    desc_age_jp: str
    desc_age_en: str
    desc_age_kr: str
    desc_bloodtype_chs: str
    desc_bloodtype_chs_t: str
    desc_bloodtype_jp: str
    desc_bloodtype_en: str
    desc_bloodtype_kr: str
    desc_cv_chs: str
    desc_cv_chs_t: str
    desc_cv_jp: str
    desc_cv_en: str
    desc_cv_kr: str
    desc_hobby_chs: str
    desc_hobby_chs_t: str
    desc_hobby_jp: str
    desc_hobby_en: str
    desc_hobby_kr: str
    desc_chs: str
    desc_item_chs: str
    desc_chs_t: str
    desc_item_chs_t: str
    desc_jp: str
    desc_item_jp: str
    desc_en: str
    desc_item_en: str
    desc_kr: str
    desc_item_kr: str
    collaboration: int
    skin_lib: _ScalarContainer[int]
    ur: int
    ur_ron: int
    ur_liqi: int
    ur_cutin: str
    limited: int
    treasure_sp: int

class Sheet_Spot_Event(_Message):
    id: int
    activity_id: int
    key_item_id: int
    key_amount: int
    unlock_task_id: int
    sort: int
    unlock_time: str
    content_path: str
    title_chs: str
    title_chs_t: str
    title_jp: str
    title_en: str
    title_kr: str
    subtitle_chs: str
    subtitle_chs_t: str
    subtitle_jp: str
    subtitle_en: str
    subtitle_kr: str
    content_chs: str
    content_chs_t: str
    content_jp: str
    content_en: str
    content_kr: str
    ending_id: _ScalarContainer[int]
    ending_res: str

class Sheet_Spot_Rewards(_Message):
    id: int
    type: int
    content_chs: str
    content_chs_t: str
    content_jp: str
    content_en: str
    content_kr: str
    reward: str

class Sheet_Spot_SkinSpot(_Message):
    id: int
    type: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str
    character_id: int
    lock_tips_chs: str
    lock_tips_chs_t: str
    lock_tips_jp: str
    lock_tips_en: str
    lock_tips_kr: str
    path: str
    exchange_item_id: int
    exchange_item_num: int
    direction: int
    no_reverse: int
    lock_reverse: int
    offset_x: int
    offset_y: int
    spot_scale: str
    effective_time: str
    lobby_offset: str
    liaoshe_offset: str
    shop_offset: str
    win_offset: str
    gameend_offset: str
    starup_offset: str
    treasure_offset: str
    ck_full_0_offset: str
    ck_full_1_offset: str
    ck_full_2_offset: str
    ck_full_3_offset: str
    ck_full_single_offset: str
    ck_half_0_offset: str
    ck_half_1_offset: str
    ck_half_2_offset: str
    ck_half_3_offset: str
    ck_half_single_offset: str
    smallhead_x: int
    smallhead_y: int
    smallhead_width: int
    full_x: int
    full_y: int
    full_width: int
    full_height: int
    half_x: int
    half_y: int
    half_width: int
    half_height: int
    spine_type: int
    spine_width: int
    spine_height: int
    pivot_x: int
    pivot_y: int
    idle: str
    greeting: int
    celebrate: int
    click: int
    greeting_init: int
    click2: int
    celebrate_idle: int
    illust_data: str

class Sheet_Spot_Spot(_Message):
    id: int
    unique_id: int
    type: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    level_limit: int
    is_married: int
    lock_tips_chs: str
    lock_tips_chs_t: str
    lock_tips_jp: str
    lock_tips_en: str
    lock_tips_kr: str
    queque: int
    content_chs: str
    content_chs_t: str
    content_jp: str
    content_en: str
    content_kr: str
    content_path: str
    jieju: _ScalarContainer[int]

class Sheet_Str_Event(_Message):
    id: int
    type: str
    chs: str
    chs_t: str
    jp: str
    en: str
    kr: str

class Sheet_Str_Str(_Message):
    id: int
    type: str
    chs: str
    chs_t: str
    jp: str
    en: str
    kr: str

class Sheet_Tournament_Tournaments(_Message):
    id: int
    name: str
    game_ticket_id: int

class Sheet_Tutorial_Init(_Message):
    episode_id: int
    dora: str
    rival: str
    init_score: str
    paihe: str
    chang: int
    ju: int
    benchang: int
    first_position: int
    view_position: int
    start_shoupai: str
    start_ming: str
    end_shoupai: str
    end_ming: str
    end_yaku: str
    ura_dora: str
    end_fu: int
    hu_score: int
    flow_score: str

class Sheet_Tutorial_Step(_Message):
    episode_id: int
    id: int
    seat: int
    act_type: int
    act_param: str
    tingpai_param: str
    is_zhenting: int
    str_type: int
    str_id: int
    view_ui_hand: int
    pic_path: str
    button_show: str
    button_pai: str
    player_act: int
    player_param: str

class Sheet_Vip_Vip(_Message):
    id: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    img: str
    desc_chs: str
    desc_chs_t: str
    desc_jp: str
    desc_en: str
    desc_kr: str
    charge: int
    gift_limit: int
    friend_added: int
    shop_free_refresh: int
    shop_refresh_limit: int
    buddy_bonus: int
    favourite_limit: int
    title_id: int
    rewards: _ScalarContainer[str]

class Sheet_Voice_Event(_Message):
    id: int
    words_chs: str
    words_chs_t: str
    words_jp: str
    words_en: str
    words_kr: str
    category: int
    type: str
    stage: int
    time_length: float
    path: str
    volume_fix: float

class Sheet_Voice_Sound(_Message):
    id: int
    name_chs: str
    name_chs_t: str
    name_jp: str
    name_en: str
    name_kr: str
    words_chs: str
    words_chs_t: str
    words_jp: str
    words_en: str
    words_kr: str
    category: int
    type: str
    level_limit: int
    bond_limit: int
    time_length: float
    path: str
    hide: int
    date_limit: str

class Sheet_Voice_Spot(_Message):
    id: int
    character: int
    type: int
    path: str
    type_desc: str

class NotifyAccountChallengeTaskUpdate(_Message):
    progresses: _MessageContainer["TaskProgress"]
    level: int
    refresh_count: int
    match_count: int
    ticket_id: int
    rewarded_season: _ScalarContainer[int]

class NotifyAccountLogout(_Message):
    ...

class NotifyAccountRandomTaskUpdate(_Message):
    progresses: _MessageContainer["TaskProgress"]

class NotifyAccountUpdate(_Message):
    update: "AccountUpdate"

class NotifyActivityChange(_Message):
    new_activities: _MessageContainer["Activity"]
    end_activities: _ScalarContainer[int]

class NotifyActivityChanges(_Message):
    club: "ActivityMajClubChanges"

class NotifyActivityPeriodTaskUpdate(_Message):
    progresses: _MessageContainer["TaskProgress"]

class NotifyActivityPointV2(_Message):
    activity_points: _MessageContainer["NotifyActivityPointV2.ActivityPoint"]

    class ActivityPoint(_Message):
        activity_id: int
        point: int

class NotifyActivityRewardV2(_Message):
    activity_reward: _MessageContainer["NotifyActivityRewardV2.ActivityReward"]

    class ActivityReward(_Message):
        activity_id: int
        rewards: _MessageContainer["RewardSlot"]

class NotifyActivitySegmentTaskUpdate(_Message):
    progresses: _MessageContainer["SegmentTaskProgress"]

class NotifyActivityTaskUpdate(_Message):
    progresses: _MessageContainer["TaskProgress"]

class NotifyActivityUpdate(_Message):
    list: _MessageContainer["NotifyActivityUpdate.FeedActivityData"]

    class FeedActivityData(_Message):
        activity_id: int
        feed_count: int
        friend_receive_data: "NotifyActivityUpdate.FeedActivityData.CountWithTimeData"
        friend_send_data: "NotifyActivityUpdate.FeedActivityData.CountWithTimeData"
        gift_inbox: _MessageContainer["NotifyActivityUpdate.FeedActivityData.GiftBoxData"]

        class CountWithTimeData(_Message):
            count: int
            last_update_time: int

        class GiftBoxData(_Message):
            id: int
            item_id: int
            count: int
            from_account_id: int
            time: int
            received: int

class NotifyAFKResult(_Message):
    type: int
    ban_end_time: int
    game_uuid: str

class NotifyAnnouncementUpdate(_Message):
    update_list: _MessageContainer["NotifyAnnouncementUpdate.AnnouncementUpdate"]

    class AnnouncementUpdate(_Message):
        lang: str
        platform: str

class NotifyAnotherLogin(_Message):
    ...

class NotifyClientMessage(_Message):
    sender: "PlayerBaseView"
    type: int
    content: str

class NotifyConnectionShutdown(_Message):
    reason: int
    close_at: int

class NotifyCustomContestAccountMsg(_Message):
    unique_id: int
    account_id: int
    sender: str
    content: str
    verified: int

class NotifyCustomContestState(_Message):
    unique_id: int
    state: int

class NotifyCustomContestSystemMsg(_Message):
    unique_id: int
    type: int
    uuid: str
    game_start: "CustomizedContestGameStart"
    game_end: "CustomizedContestGameEnd"

class NotifyCustomizedContestPlanCancel(_Message):
    unique_id: int
    uuid: str

class NotifyCustomizedContestPlanReady(_Message):
    game_plan: "CustomizedContestGamePlan"

class NotifyCustomizedContestReady(_Message):
    unique_id: int
    ready: int
    reason: int

class NotifyCustomizedContestRuleModify(_Message):
    unique_id: int
    auto_match: int

class NotifyDailyTaskUpdate(_Message):
    progresses: _MessageContainer["TaskProgress"]
    max_daily_task_count: int
    refresh_count: int

class NotifyDeleteMail(_Message):
    mail_id_list: _ScalarContainer[int]

class NotifyFriendChange(_Message):
    account_id: int
    type: int
    friend: "Friend"

class NotifyFriendStateChange(_Message):
    target_id: int
    active_state: "AccountActiveState"

class NotifyFriendViewChange(_Message):
    target_id: int
    base: "PlayerBaseView"

class NotifyGameFinishRewardV2(_Message):
    mode_id: int
    level_change: "NotifyGameFinishRewardV2.LevelChange"
    match_chest: "NotifyGameFinishRewardV2.MatchChest"
    main_character: "NotifyGameFinishRewardV2.MainCharacter"
    character_gift: "NotifyGameFinishRewardV2.CharacterGift"
    badges: _MessageContainer["BadgeAchieveProgress"]
    mr_change_list: _MessageContainer["NotifyGameFinishRewardV2.MrChange"]
    peak_template_id: int

    class LevelChange(_Message):
        origin: "AccountLevel"
        final: "AccountLevel"
        type: int

    class MatchChest(_Message):
        chest_id: int
        origin: int
        final: int
        is_graded: bool
        rewards: _MessageContainer["RewardSlot"]

    class MainCharacter(_Message):
        level: int
        exp: int
        add: int

    class CharacterGift(_Message):
        origin: int
        final: int
        add: int
        is_graded: bool

    class MrChange(_Message):
        account_id: int
        category: int
        origin: int
        final: int
        origin_rank: int
        final_rank: int

class NotifyGiftSendRefresh(_Message):
    ...

class NotifyIntervalUpdate(_Message):
    ...

class NotifyLeaderboardPointV2(_Message):
    leaderboard_points: _MessageContainer["NotifyLeaderboardPointV2.LeaderboardPoint"]

    class LeaderboardPoint(_Message):
        leaderboard_id: int
        point: int

class NotifyLoginQueueFinished(_Message):
    ...

class NotifyMaintainNotice(_Message):
    ...

class NotifyMatchFailed(_Message):
    sid: str

class NotifyMatchGameStart(_Message):
    game_url: str
    connect_token: str
    game_uuid: str
    match_mode_id: int
    location: str
    mr_list: _MessageContainer["NotifyMatchGameStart.MrItem"]

    class MrItem(_Message):
        account_id: int
        mr: int
        category: int
        rank: int

class NotifyMatchTimeout(_Message):
    sid: str

class NotifyNewComment(_Message):
    ...

class NotifyNewFriendApply(_Message):
    account_id: int
    apply_time: int
    removed_id: int

class NotifyNewMail(_Message):
    mail: "Mail"

class NotifyPayResult(_Message):
    pay_result: int
    order_id: str
    goods_id: int
    new_month_ticket: int
    resource_modify: _MessageContainer["NotifyPayResult.ResourceModify"]

    class ResourceModify(_Message):
        id: int
        count: int
        final: int

class NotifyReviveCoinUpdate(_Message):
    has_gained: bool

class NotifyRollingNotice(_Message):
    ...

class NotifyRoomGameStart(_Message):
    game_url: str
    connect_token: str
    game_uuid: str
    location: str

class NotifyRoomKickOut(_Message):
    ...

class NotifyRoomPlayerDressing(_Message):
    account_id: int
    dressing: bool
    account_list: "NotifyRoomPlayerDressing.AccountDressingState"
    seq: int

    class AccountDressingState(_Message):
        account_id: int
        dressing: bool

class NotifyRoomPlayerReady(_Message):
    account_id: int
    ready: bool
    account_list: "NotifyRoomPlayerReady.AccountReadyState"
    seq: int

    class AccountReadyState(_Message):
        account_id: int
        ready: bool

class NotifyRoomPlayerUpdate(_Message):
    owner_id: int
    robot_count: int
    player_list: _MessageContainer["PlayerGameView"]
    seq: int
    robots: _MessageContainer["PlayerGameView"]
    positions: _ScalarContainer[int]

class NotifySeerReport(_Message):
    report: "SeerBrief"

class NotifyServerSetting(_Message):
    settings: "ServerSettings"

class NotifyShopUpdate(_Message):
    shop_info: "ShopInfo"

class NotifyVipLevelChange(_Message):
    gift_limit: int
    friend_max_count: int
    zhp_free_refresh_limit: int
    zhp_cost_refresh_limit: int
    buddy_bonus: float
    record_collect_limit: int

# 顶层消息 1405 个；嵌套类型按点号内联，与运行时 liqi_pb2.Foo.Bar 对应
