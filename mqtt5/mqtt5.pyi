import enum
import typing

class ConnAckReasonCode(enum.IntEnum):
    SUCCESS = 0
    UNSPECIFIED_ERROR = 128
    MALFORMED_PACKET = 129
    PROTOCOL_ERROR = 130
    IMPLEMENTATION_SPECIFIC_ERROR = 131
    UNSUPPORTED_PROTOCOL_VERSION = 132
    CLIENT_ID_NOT_VALID = 133
    BAD_USER_NAME_OR_PASSWORD = 134
    NOT_AUTHORIZED = 135
    SERVER_UNAVAILABLE = 136
    SERVER_BUSY = 137
    BANNED = 138
    BAD_AUTHENTICATION_METHOD = 140
    TOPIC_NAME_INVALID = 144
    PACKET_TOO_LARGE = 149
    QUOTA_EXCEEDED = 151
    PAYLOAD_FORMAT_INVALID = 153
    RETAIN_NOT_SUPPORTED = 154
    QUALITY_NOT_SUPPORTED = 155
    USE_ANOTHER_SERVER = 156
    SERVER_MOVED = 157
    CONNECTION_RATE_EXCEEDED = 159

class PubAckReasonCode(enum.IntEnum):
    SUCCESS = 0
    NO_MATCHING_SUBSCRIBERS = 16
    UNSPECIFIED_ERROR = 128
    IMPLEMENTATION_SPECIFIC_ERROR = 131
    NOT_AUTHORIZED = 135
    TOPIC_NAME_INVALID = 144
    PACKET_ID_IN_USE = 145
    QUOTA_EXCEEDED = 151
    PAYLOAD_FORMAT_INVALID = 153

class PubRecReasonCode(enum.IntEnum):
    SUCCESS = 0
    NO_MATCHING_SUBSCRIBERS = 16
    UNSPECIFIED_ERROR = 128
    IMPLEMENTATION_SPECIFIC_ERROR = 131
    NOT_AUTHORIZED = 135
    TOPIC_NAME_INVALID = 144
    PACKET_ID_IN_USE = 145
    QUOTA_EXCEEDED = 151
    PAYLOAD_FORMAT_INVALID = 153

class PubRelReasonCode(enum.IntEnum):
    SUCCESS = 0
    PACKET_ID_NOT_FOUND = 146

class PubCompReasonCode(enum.IntEnum):
    SUCCESS = 0
    PACKET_ID_NOT_FOUND = 146

class SubAckReasonCode(enum.IntEnum):
    GRANTED_QOS_AT_MOST_ONCE = 0
    GRANTED_QOS_AT_LEAST_ONCE = 1
    GRANTED_QOS_EXACTLY_ONCE = 2
    UNSPECIFIED_ERROR = 128
    IMPLEMENTATION_SPECIFIC_ERROR = 131
    NOT_AUTHORIZED = 135
    TOPIC_FILTER_INVALID = 143
    PACKET_ID_IN_USE = 145
    QUOTA_EXCEEDED = 151
    SHARED_SUBSCRIPTIONS_NOT_SUPPORTED = 158
    SUBSCRIPTION_IDS_NOT_SUPPORTED = 161
    WILDCARD_SUBSCRIPTIONS_NOT_SUPPORTED = 162

class UnsubAckReasonCode(enum.IntEnum):
    SUCCESS = 0
    NO_SUBSCRIPTION_EXISTED = 17
    UNSPECIFIED_ERROR = 128
    IMPLEMENTATION_SPECIFIC_ERROR = 131
    NOT_AUTHORIZED = 135
    TOPIC_FILTER_INVALID = 143
    PACKET_ID_IN_USE = 145

class DisconnectReasonCode(enum.IntEnum):
    NORMAL_DISCONNECTION = 0
    DISCONNECT_WITH_WILL_MESSAGE = 4
    UNSPECIFIED_ERROR = 128
    MALFORMED_PACKET = 129
    PROTOCOL_ERROR = 130
    IMPLEMENTATION_SPECIFIC_ERROR = 131
    NOT_AUTHORIZED = 135
    SERVER_BUSY = 137
    SERVER_SHUTTING_DOWN = 139
    KEEP_ALIVE_TIMEOUT = 141
    SESSION_TAKEN_OVER = 142
    TOPIC_FILTER_INVALID = 143
    TOPIC_NAME_INVALID = 144
    RECEIVE_MAX_EXCEEDED = 147
    TOPIC_ALIAS_INVALID = 148
    PACKET_TOO_LARGE = 149
    MESSAGE_RATE_TOO_HIGH = 150
    QUOTA_EXCEEDED = 151
    ADMINISTRATIVE_ACTION = 152
    PAYLOAD_FORMAT_INVALID = 153
    RETAIN_NOT_SUPPORTED = 154
    QOS_NOT_SUPPORTED = 155
    USE_ANOTHER_SERVER = 156
    SERVER_MOVED = 157
    SHARED_SUBSCRIPTIONS_NOT_SUPPORTED = 158
    CONNECTION_RATE_EXCEEDED = 159
    MAX_CONNECT_TIME = 160
    SUBSCRIPTION_IDS_NOT_SUPPORTED = 161
    WILDCARD_SUBSCRIPTIONS_NOT_SUPPORTED = 162

class AuthReasonCode(enum.IntEnum):
    SUCCESS = 0
    CONTINUE_AUTHENTICATION = 24
    RE_AUTHENTICATE = 25

class QoS(enum.IntEnum):
    AT_MOST_ONCE = 0
    AT_LEAST_ONCE = 1
    EXACTLY_ONCE = 2

class RetainHandling(enum.IntEnum):
    SEND_ALWAYS = 0
    SEND_IF_SUBSCRIPTION_NOT_EXISTS = 1
    SEND_NEVER = 2

class Will:
    @property
    def topic(self) -> str: ...
    @property
    def payload(self) -> bytes | None: ...
    @property
    def qos(self) -> QoS: ...
    @property
    def retain(self) -> bool: ...
    @property
    def payload_format_indicator(self) -> int: ...
    @property
    def message_expiry_interval(self) -> int | None: ...
    @property
    def content_type(self) -> str | None: ...
    @property
    def response_topic(self) -> str | None: ...
    @property
    def correlation_data(self) -> bytes | None: ...
    @property
    def will_delay_interval(self) -> int: ...
    @property
    def user_properties(self) -> list[tuple[str, str]]: ...
    def __init__(
        self,
        topic: str,
        *,
        payload: bytes | None = None,
        qos: QoS = QoS.AT_MOST_ONCE,
        retain: bool = False,
        payload_format_indicator: int = 0,
        message_expiry_interval: int | None = None,
        content_type: str | None = None,
        response_topic: str | None = None,
        correlation_data: bytes | None = None,
        will_delay_interval: int = 0,
        user_properties: list[tuple[str, str]] | None = None,
    ) -> None: ...

class TopicFilter:
    @property
    def pattern(self) -> str: ...
    @property
    def max_qos(self) -> QoS: ...
    @property
    def no_local(self) -> bool: ...
    @property
    def retain_as_published(self) -> bool: ...
    @property
    def retain_handling(self) -> RetainHandling: ...
    def __init__(
        self,
        pattern: str,
        *,
        max_qos: QoS = QoS.EXACTLY_ONCE,
        no_local: bool = False,
        retain_as_published: bool = True,
        retain_handling: RetainHandling = RetainHandling.SEND_ALWAYS,
    ) -> None: ...

class ConnectPacket:
    @property
    def client_id(self) -> str: ...
    @property
    def username(self) -> str | None: ...
    @property
    def password(self) -> bytes | None: ...
    @property
    def clean_start(self) -> bool: ...
    @property
    def will(self) -> Will | None: ...
    @property
    def keep_alive(self) -> int: ...
    @property
    def session_expiry_interval(self) -> int: ...
    @property
    def authentication_method(self) -> str | None: ...
    @property
    def authentication_data(self) -> bytes | None: ...
    @property
    def request_problem_info(self) -> bool: ...
    @property
    def request_response_info(self) -> bool: ...
    @property
    def receive_max(self) -> int: ...
    @property
    def topic_alias_max(self) -> int: ...
    @property
    def max_packet_size(self) -> int | None: ...
    @property
    def user_properties(self) -> list[tuple[str, str]]: ...
    def __init__(
        self,
        client_id: str,
        *,
        username: str | None = None,
        password: bytes | None = None,
        clean_start: bool = False,
        will: Will | None = None,
        keep_alive: int = 0,
        session_expiry_interval: int = 0,
        authentication_method: str | None = None,
        authentication_data: bytes | None = None,
        request_problem_info: bool = True,
        request_response_info: bool = False,
        receive_max: int = 65535,
        topic_alias_max: int = 0,
        max_packet_size: int | None = None,
        user_properties: list[tuple[str, str]] | None = None,
    ) -> None: ...
    def write(self) -> bytes: ...

class ConnAckPacket:
    @property
    def session_present(self) -> bool: ...
    @property
    def reason_code(self) -> ConnAckReasonCode: ...
    @property
    def session_expiry_interval(self) -> int | None: ...
    @property
    def assigned_client_id(self) -> str | None: ...
    @property
    def server_keep_alive(self) -> int | None: ...
    @property
    def authentication_method(self) -> str | None: ...
    @property
    def authentication_data(self) -> bytes | None: ...
    @property
    def response_info(self) -> str | None: ...
    @property
    def server_reference(self) -> str | None: ...
    @property
    def reason_str(self) -> str | None: ...
    @property
    def receive_max(self) -> int: ...
    @property
    def topic_alias_max(self) -> int: ...
    @property
    def max_qos(self) -> QoS: ...
    @property
    def retain_available(self) -> bool: ...
    @property
    def max_packet_size(self) -> int | None: ...
    @property
    def wildcard_subscription_available(self) -> bool: ...
    @property
    def subscription_id_available(self) -> bool: ...
    @property
    def shared_subscription_available(self) -> bool: ...
    @property
    def user_properties(self) -> list[tuple[str, str]]: ...
    def __init__(
        self,
        *,
        session_present: bool = False,
        reason_code: ConnAckReasonCode = ConnAckReasonCode.SUCCESS,
        session_expiry_interval: int | None = None,
        assigned_client_id: str | None = None,
        server_keep_alive: int | None = None,
        authentication_method: str | None = None,
        authentication_data: bytes | None = None,
        response_info: str | None = None,
        server_reference: str | None = None,
        reason_str: str | None = None,
        receive_max: int = 65535,
        topic_alias_max: int = 0,
        max_qos: QoS = QoS.EXACTLY_ONCE,
        retain_available: bool = True,
        max_packet_size: int | None = None,
        wildcard_subscription_available: bool = True,
        subscription_id_available: bool = True,
        shared_subscription_available: bool = True,
        user_properties: list[tuple[str, str]] | None = None,
    ) -> None: ...
    def write(self) -> bytes: ...

class PublishPacket:
    @property
    def topic(self) -> str: ...
    @property
    def payload(self) -> bytes: ...
    @property
    def qos(self) -> QoS: ...
    @property
    def retain(self) -> bool: ...
    @property
    def packet_id(self) -> int | None: ...
    @property
    def duplicate(self) -> bool: ...
    @property
    def payload_format_indicator(self) -> int: ...
    @property
    def message_expiry_interval(self) -> int | None: ...
    @property
    def content_type(self) -> str | None: ...
    @property
    def response_topic(self) -> str | None: ...
    @property
    def correlation_data(self) -> bytes | None: ...
    @property
    def subscription_ids(self) -> list[int]: ...
    @property
    def topic_alias(self) -> int | None: ...
    @property
    def user_properties(self) -> list[tuple[str, str]]: ...
    def __init__(
        self,
        topic: str,
        payload: bytes,
        *,
        qos: QoS = QoS.AT_MOST_ONCE,
        retain: bool = False,
        packet_id: int | None = None,
        duplicate: bool = False,
        payload_format_indicator: int = 0,
        message_expiry_interval: int | None = None,
        content_type: str | None = None,
        response_topic: str | None = None,
        correlation_data: bytes | None = None,
        subscription_ids: list[int] | None = None,
        topic_alias: int | None = None,
        user_properties: list[tuple[str, str]] | None = None,
    ) -> None: ...
    def write(self) -> bytes: ...

class PubAckPacket:
    @property
    def packet_id(self) -> int: ...
    @property
    def reason_code(self) -> PubAckReasonCode: ...
    @property
    def reason_str(self) -> str | None: ...
    @property
    def user_properties(self) -> list[tuple[str, str]]: ...
    def __init__(
        self,
        packet_id: int,
        *,
        reason_code: PubAckReasonCode = PubAckReasonCode.SUCCESS,
        reason_str: str | None = None,
        user_properties: list[tuple[str, str]] | None = None,
    ) -> None: ...
    def write(self) -> bytes: ...

class PubRecPacket:
    @property
    def packet_id(self) -> int: ...
    @property
    def reason_code(self) -> PubRecReasonCode: ...
    @property
    def reason_str(self) -> str | None: ...
    @property
    def user_properties(self) -> list[tuple[str, str]]: ...
    def __init__(
        self,
        packet_id: int,
        *,
        reason_code: PubRecReasonCode = PubRecReasonCode.SUCCESS,
        reason_str: str | None = None,
        user_properties: list[tuple[str, str]] | None = None,
    ) -> None: ...
    def write(self) -> bytes: ...

class PubRelPacket:
    @property
    def packet_id(self) -> int: ...
    @property
    def reason_code(self) -> PubRelReasonCode: ...
    @property
    def reason_str(self) -> str | None: ...
    @property
    def user_properties(self) -> list[tuple[str, str]]: ...
    def __init__(
        self,
        packet_id: int,
        *,
        reason_code: PubRelReasonCode = PubRelReasonCode.SUCCESS,
        reason_str: str | None = None,
        user_properties: list[tuple[str, str]] | None = None,
    ) -> None: ...
    def write(self) -> bytes: ...

class PubCompPacket:
    @property
    def packet_id(self) -> int: ...
    @property
    def reason_code(self) -> PubCompReasonCode: ...
    @property
    def reason_str(self) -> str | None: ...
    @property
    def user_properties(self) -> list[tuple[str, str]]: ...
    def __init__(
        self,
        packet_id: int,
        *,
        reason_code: PubCompReasonCode = PubCompReasonCode.SUCCESS,
        reason_str: str | None = None,
        user_properties: list[tuple[str, str]] | None = None,
    ) -> None: ...
    def write(self) -> bytes: ...

class SubscribePacket:
    @property
    def packet_id(self) -> int: ...
    @property
    def topic_filters(self) -> list[TopicFilter]: ...
    @property
    def subscription_id(self) -> int | None: ...
    @property
    def user_properties(self) -> list[tuple[str, str]]: ...
    def __init__(
        self,
        packet_id: int,
        topic_filters: list[TopicFilter],
        *,
        subscription_id: int | None = None,
        user_properties: list[tuple[str, str]] | None = None,
    ) -> None: ...
    def write(self) -> bytes: ...

class SubAckPacket:
    @property
    def packet_id(self) -> int: ...
    @property
    def reason_codes(self) -> list[SubAckReasonCode]: ...
    @property
    def reason_str(self) -> str | None: ...
    @property
    def user_properties(self) -> list[tuple[str, str]]: ...
    def __init__(
        self,
        packet_id: int,
        reason_codes: list[SubAckReasonCode],
        *,
        reason_str: str | None = None,
        user_properties: list[tuple[str, str]] | None = None,
    ) -> None: ...
    def write(self) -> bytes: ...

class UnsubscribePacket:
    @property
    def packet_id(self) -> int: ...
    @property
    def patterns(self) -> list[str]: ...
    @property
    def user_properties(self) -> list[tuple[str, str]]: ...
    def __init__(
        self,
        packet_id: int,
        patterns: list[str],
        *,
        user_properties: list[tuple[str, str]] | None = None,
    ) -> None: ...
    def write(self) -> bytes: ...

class UnsubAckPacket:
    @property
    def packet_id(self) -> int: ...
    @property
    def reason_codes(self) -> list[UnsubAckReasonCode]: ...
    @property
    def reason_str(self) -> str | None: ...
    @property
    def user_properties(self) -> list[tuple[str, str]]: ...
    def __init__(
        self,
        packet_id: int,
        reason_codes: list[UnsubAckReasonCode],
        *,
        reason_str: str | None = None,
        user_properties: list[tuple[str, str]] | None = None,
    ) -> None: ...
    def write(self) -> bytes: ...

class PingReqPacket:
    def __init__(self) -> None: ...
    def write(self) -> bytes: ...

class PingRespPacket:
    def __init__(self) -> None: ...
    def write(self) -> bytes: ...

class DisconnectPacket:
    @property
    def reason_code(self) -> DisconnectReasonCode: ...
    @property
    def session_expiry_interval(self) -> int | None: ...
    @property
    def server_reference(self) -> str | None: ...
    @property
    def reason_str(self) -> str | None: ...
    @property
    def user_properties(self) -> list[tuple[str, str]]: ...
    def __init__(
        self,
        *,
        reason_code: DisconnectReasonCode = DisconnectReasonCode.NORMAL_DISCONNECTION,
        session_expiry_interval: int | None = None,
        server_reference: str | None = None,
        reason_str: str | None = None,
        user_properties: list[tuple[str, str]] | None = None,
    ) -> None: ...
    def write(self) -> bytes: ...

class AuthPacket:
    @property
    def reason_code(self) -> AuthReasonCode: ...
    @property
    def authentication_method(self) -> str | None: ...
    @property
    def authentication_data(self) -> bytes | None: ...
    @property
    def reason_str(self) -> str | None: ...
    @property
    def user_properties(self) -> list[tuple[str, str]]: ...
    def __init__(
        self,
        *,
        reason_code: AuthReasonCode = AuthReasonCode.SUCCESS,
        authentication_method: str | None = None,
        authentication_data: bytes | None = None,
        reason_str: str | None = None,
        user_properties: list[tuple[str, str]] | None = None,
    ) -> None: ...
    def write(self) -> bytes: ...

Packet: typing.TypeAlias = (
    ConnectPacket
    | ConnAckPacket
    | PublishPacket
    | PubAckPacket
    | PubRecPacket
    | PubRelPacket
    | PubCompPacket
    | SubscribePacket
    | SubAckPacket
    | UnsubscribePacket
    | UnsubAckPacket
    | PingReqPacket
    | PingRespPacket
    | DisconnectPacket
    | AuthPacket
)

def read(buffer: memoryview) -> tuple[Packet, int]: ...
