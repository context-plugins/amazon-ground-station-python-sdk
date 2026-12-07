from . import enums
from .agent_details import AgentDetails, AgentDetailsDict
from .agent_request import AgentRequest, AgentRequestDict
from .agent_request_update_agent_status import AgentRequestUpdateAgentStatus, AgentRequestUpdateAgentStatusDict
from .aggregate_status import AggregateStatus, AggregateStatusDict
from .antenna_demod_decode_details import AntennaDemodDecodeDetails, AntennaDemodDecodeDetailsDict
from .antenna_downlink_config import AntennaDownlinkConfig, AntennaDownlinkConfigDict
from .antenna_downlink_demod_decode_config import AntennaDownlinkDemodDecodeConfig, AntennaDownlinkDemodDecodeConfigDict
from .antenna_list_item import AntennaListItem, AntennaListItemDict
from .antenna_uplink_config import AntennaUplinkConfig, AntennaUplinkConfigDict
from .aws_ground_station_agent_endpoint import AwsGroundStationAgentEndpoint, AwsGroundStationAgentEndpointDict
from .az_el_ephemeris import AzElEphemeris, AzElEphemerisDict
from .az_el_ephemeris_filter import AzElEphemerisFilter, AzElEphemerisFilterDict
from .az_el_program_track_settings import AzElProgramTrackSettings, AzElProgramTrackSettingsDict
from .az_el_segment import AzElSegment, AzElSegmentDict
from .az_el_segments import AzElSegments, AzElSegmentsDict
from .az_el_segments_data import AzElSegmentsData, AzElSegmentsDataDict
from .component_status_data import ComponentStatusData, ComponentStatusDataDict
from .component_version import ComponentVersion, ComponentVersionDict
from .config_details import ConfigDetails, ConfigDetailsDict
from .config_id_response import ConfigIdResponse, ConfigIdResponseDict
from .config_list_item import ConfigListItem, ConfigListItemDict
from .config_request import ConfigRequest, ConfigRequestDict
from .config_request_update_config import ConfigRequestUpdateConfig, ConfigRequestUpdateConfigDict
from .config_type_data import ConfigTypeData, ConfigTypeDataDict
from .connection_details import ConnectionDetails, ConnectionDetailsDict
from .contact_data import ContactData, ContactDataDict
from .contact_id_response import ContactIdResponse, ContactIdResponseDict
from .contact_request import ContactRequest, ContactRequestDict
from .contact_reservation_details import ContactReservationDetails, ContactReservationDetailsDict
from .contact_version import ContactVersion, ContactVersionDict
from .contact_versions_request import ContactVersionsRequest, ContactVersionsRequestDict
from .contacts_request import ContactsRequest, ContactsRequestDict
from .create_dataflow_endpoint_group_v2_response import (
    CreateDataflowEndpointGroupV2Response,
    CreateDataflowEndpointGroupV2ResponseDict,
)
from .create_endpoint_details import CreateEndpointDetails, CreateEndpointDetailsDict
from .dataflow_detail import DataflowDetail, DataflowDetailDict
from .dataflow_endpoint import DataflowEndpoint, DataflowEndpointDict
from .dataflow_endpoint_config import DataflowEndpointConfig, DataflowEndpointConfigDict
from .dataflow_endpoint_group_id_response import DataflowEndpointGroupIdResponse, DataflowEndpointGroupIdResponseDict
from .dataflow_endpoint_group_request import DataflowEndpointGroupRequest, DataflowEndpointGroupRequestDict
from .dataflow_endpoint_group_v2_request import DataflowEndpointGroupV2Request, DataflowEndpointGroupV2RequestDict
from .dataflow_endpoint_list_item import DataflowEndpointListItem, DataflowEndpointListItemDict
from .decode_config import DecodeConfig, DecodeConfigDict
from .demodulation_config import DemodulationConfig, DemodulationConfigDict
from .dependency_exception import DependencyException, DependencyExceptionDict
from .dependency_exception_error import DependencyExceptionError, DependencyExceptionErrorDict
from .describe_contact_response import DescribeContactResponse, DescribeContactResponseDict
from .describe_contact_version_response import DescribeContactVersionResponse, DescribeContactVersionResponseDict
from .describe_ephemeris_response import DescribeEphemerisResponse, DescribeEphemerisResponseDict
from .destination import Destination, DestinationDict
from .discovery_data import DiscoveryData, DiscoveryDataDict
from .downlink_aws_ground_station_agent_endpoint import (
    DownlinkAwsGroundStationAgentEndpoint,
    DownlinkAwsGroundStationAgentEndpointDict,
)
from .downlink_aws_ground_station_agent_endpoint_details import (
    DownlinkAwsGroundStationAgentEndpointDetails,
    DownlinkAwsGroundStationAgentEndpointDetailsDict,
)
from .downlink_connection_details import DownlinkConnectionDetails, DownlinkConnectionDetailsDict
from .downlink_dataflow_details import DownlinkDataflowDetails, DownlinkDataflowDetailsDict
from .eirp import Eirp, EirpDict
from .elevation import Elevation, ElevationDict
from .endpoint_details import EndpointDetails, EndpointDetailsDict
from .ephemerides_request import EphemeridesRequest, EphemeridesRequestDict
from .ephemeris_data import EphemerisData, EphemerisDataDict
from .ephemeris_description import EphemerisDescription, EphemerisDescriptionDict
from .ephemeris_error_reason import EphemerisErrorReason, EphemerisErrorReasonDict
from .ephemeris_filter import EphemerisFilter, EphemerisFilterDict
from .ephemeris_id_response import EphemerisIdResponse, EphemerisIdResponseDict
from .ephemeris_item import EphemerisItem, EphemerisItemDict
from .ephemeris_meta_data import EphemerisMetaData, EphemerisMetaDataDict
from .ephemeris_request import EphemerisRequest, EphemerisRequestDict
from .ephemeris_request_update_ephemeris import EphemerisRequestUpdateEphemeris, EphemerisRequestUpdateEphemerisDict
from .ephemeris_response_data import EphemerisResponseData, EphemerisResponseDataDict
from .ephemeris_type_description import EphemerisTypeDescription, EphemerisTypeDescriptionDict
from .frequency import Frequency, FrequencyDict
from .frequency_bandwidth import FrequencyBandwidth, FrequencyBandwidthDict
from .get_agent_configuration_response import GetAgentConfigurationResponse, GetAgentConfigurationResponseDict
from .get_agent_task_response_url_response import GetAgentTaskResponseUrlResponse, GetAgentTaskResponseUrlResponseDict
from .get_config_response import GetConfigResponse, GetConfigResponseDict
from .get_dataflow_endpoint_group_response import GetDataflowEndpointGroupResponse, GetDataflowEndpointGroupResponseDict
from .get_minute_usage_response import GetMinuteUsageResponse, GetMinuteUsageResponseDict
from .get_mission_profile_response import GetMissionProfileResponse, GetMissionProfileResponseDict
from .get_satellite_response import GetSatelliteResponse, GetSatelliteResponseDict
from .ground_station_data import GroundStationData, GroundStationDataDict
from .ground_station_reservation_list_item import GroundStationReservationListItem, GroundStationReservationListItemDict
from .integer_range import IntegerRange, IntegerRangeDict
from .invalid_parameter_exception import InvalidParameterException, InvalidParameterExceptionDict
from .invalid_parameter_exception_error import InvalidParameterExceptionError, InvalidParameterExceptionErrorDict
from .iso8601_time_range import Iso8601TimeRange, Iso8601TimeRangeDict
from .kinesis_data_stream_data import KinesisDataStreamData, KinesisDataStreamDataDict
from .kms_key import KmsKey, KmsKeyDict
from .list_antennas_response import ListAntennasResponse, ListAntennasResponseDict
from .list_configs_response import ListConfigsResponse, ListConfigsResponseDict
from .list_contact_versions_response import ListContactVersionsResponse, ListContactVersionsResponseDict
from .list_contacts_response import ListContactsResponse, ListContactsResponseDict
from .list_dataflow_endpoint_groups_response import (
    ListDataflowEndpointGroupsResponse,
    ListDataflowEndpointGroupsResponseDict,
)
from .list_ephemerides_response import ListEphemeridesResponse, ListEphemeridesResponseDict
from .list_ground_station_reservations_response import (
    ListGroundStationReservationsResponse,
    ListGroundStationReservationsResponseDict,
)
from .list_ground_stations_response import ListGroundStationsResponse, ListGroundStationsResponseDict
from .list_mission_profiles_response import ListMissionProfilesResponse, ListMissionProfilesResponseDict
from .list_satellites_response import ListSatellitesResponse, ListSatellitesResponseDict
from .list_tags_for_resource_response import ListTagsForResourceResponse, ListTagsForResourceResponseDict
from .maintenance_reservation_details import MaintenanceReservationDetails, MaintenanceReservationDetailsDict
from .minute_usage_request import MinuteUsageRequest, MinuteUsageRequestDict
from .mission_profile_id_response import MissionProfileIdResponse, MissionProfileIdResponseDict
from .mission_profile_list_item import MissionProfileListItem, MissionProfileListItemDict
from .missionprofile_request import MissionprofileRequest, MissionprofileRequestDict
from .missionprofile_request_update_mission_profile import (
    MissionprofileRequestUpdateMissionProfile,
    MissionprofileRequestUpdateMissionProfileDict,
)
from .oem_ephemeris import OemEphemeris, OemEphemerisDict
from .oem_program_track_settings import OemProgramTrackSettings, OemProgramTrackSettingsDict
from .program_track_settings import ProgramTrackSettings, ProgramTrackSettingsDict
from .ranged_connection_details import RangedConnectionDetails, RangedConnectionDetailsDict
from .ranged_socket_address import RangedSocketAddress, RangedSocketAddressDict
from .register_agent_response import RegisterAgentResponse, RegisterAgentResponseDict
from .reservation_details import ReservationDetails, ReservationDetailsDict
from .resource_in_use_exception import ResourceInUseException, ResourceInUseExceptionDict
from .resource_in_use_exception_error import ResourceInUseExceptionError, ResourceInUseExceptionErrorDict
from .resource_limit_exceeded_exception import ResourceLimitExceededException, ResourceLimitExceededExceptionDict
from .resource_limit_exceeded_exception_error import (
    ResourceLimitExceededExceptionError,
    ResourceLimitExceededExceptionErrorDict,
)
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .resource_not_found_exception_error import ResourceNotFoundExceptionError, ResourceNotFoundExceptionErrorDict
from .s3_object import S3Object, S3ObjectDict
from .s3_recording_config import S3RecordingConfig, S3RecordingConfigDict
from .s3_recording_details import S3RecordingDetails, S3RecordingDetailsDict
from .satellite_list_item import SatelliteListItem, SatelliteListItemDict
from .security_details import SecurityDetails, SecurityDetailsDict
from .service_quota_exceeded_exception import ServiceQuotaExceededException, ServiceQuotaExceededExceptionDict
from .service_quota_exceeded_exception_error import (
    ServiceQuotaExceededExceptionError,
    ServiceQuotaExceededExceptionErrorDict,
)
from .socket_address import SocketAddress, SocketAddressDict
from .source import Source, SourceDict
from .spectrum_config import SpectrumConfig, SpectrumConfigDict
from .tags_request import TagsRequest, TagsRequestDict
from .telemetry_sink_config import TelemetrySinkConfig, TelemetrySinkConfigDict
from .telemetry_sink_data import TelemetrySinkData, TelemetrySinkDataDict
from .time_az_el import TimeAzEl, TimeAzElDict
from .time_range import TimeRange, TimeRangeDict
from .tle_data import TleData, TleDataDict
from .tle_ephemeris import TleEphemeris, TleEphemerisDict
from .tle_program_track_settings import TleProgramTrackSettings, TleProgramTrackSettingsDict
from .tracking_config import TrackingConfig, TrackingConfigDict
from .tracking_overrides import TrackingOverrides, TrackingOverridesDict
from .update_agent_status_response import UpdateAgentStatusResponse, UpdateAgentStatusResponseDict
from .update_contact_response import UpdateContactResponse, UpdateContactResponseDict
from .uplink_aws_ground_station_agent_endpoint import (
    UplinkAwsGroundStationAgentEndpoint,
    UplinkAwsGroundStationAgentEndpointDict,
)
from .uplink_aws_ground_station_agent_endpoint_details import (
    UplinkAwsGroundStationAgentEndpointDetails,
    UplinkAwsGroundStationAgentEndpointDetailsDict,
)
from .uplink_connection_details import UplinkConnectionDetails, UplinkConnectionDetailsDict
from .uplink_dataflow_details import UplinkDataflowDetails, UplinkDataflowDetailsDict
from .uplink_echo_config import UplinkEchoConfig, UplinkEchoConfigDict
from .uplink_spectrum_config import UplinkSpectrumConfig, UplinkSpectrumConfigDict

__all__ = [
    "enums",
    "AgentDetails",
    "AgentDetailsDict",
    "AgentRequest",
    "AgentRequestDict",
    "AgentRequestUpdateAgentStatus",
    "AgentRequestUpdateAgentStatusDict",
    "AggregateStatus",
    "AggregateStatusDict",
    "AntennaDemodDecodeDetails",
    "AntennaDemodDecodeDetailsDict",
    "AntennaDownlinkConfig",
    "AntennaDownlinkConfigDict",
    "AntennaDownlinkDemodDecodeConfig",
    "AntennaDownlinkDemodDecodeConfigDict",
    "AntennaListItem",
    "AntennaListItemDict",
    "AntennaUplinkConfig",
    "AntennaUplinkConfigDict",
    "AwsGroundStationAgentEndpoint",
    "AwsGroundStationAgentEndpointDict",
    "AzElEphemeris",
    "AzElEphemerisDict",
    "AzElEphemerisFilter",
    "AzElEphemerisFilterDict",
    "AzElProgramTrackSettings",
    "AzElProgramTrackSettingsDict",
    "AzElSegment",
    "AzElSegmentDict",
    "AzElSegments",
    "AzElSegmentsData",
    "AzElSegmentsDataDict",
    "AzElSegmentsDict",
    "ComponentStatusData",
    "ComponentStatusDataDict",
    "ComponentVersion",
    "ComponentVersionDict",
    "ConfigDetails",
    "ConfigDetailsDict",
    "ConfigIdResponse",
    "ConfigIdResponseDict",
    "ConfigListItem",
    "ConfigListItemDict",
    "ConfigRequest",
    "ConfigRequestDict",
    "ConfigRequestUpdateConfig",
    "ConfigRequestUpdateConfigDict",
    "ConfigTypeData",
    "ConfigTypeDataDict",
    "ConnectionDetails",
    "ConnectionDetailsDict",
    "ContactData",
    "ContactDataDict",
    "ContactIdResponse",
    "ContactIdResponseDict",
    "ContactRequest",
    "ContactRequestDict",
    "ContactReservationDetails",
    "ContactReservationDetailsDict",
    "ContactVersion",
    "ContactVersionDict",
    "ContactVersionsRequest",
    "ContactVersionsRequestDict",
    "ContactsRequest",
    "ContactsRequestDict",
    "CreateDataflowEndpointGroupV2Response",
    "CreateDataflowEndpointGroupV2ResponseDict",
    "CreateEndpointDetails",
    "CreateEndpointDetailsDict",
    "DataflowDetail",
    "DataflowDetailDict",
    "DataflowEndpoint",
    "DataflowEndpointConfig",
    "DataflowEndpointConfigDict",
    "DataflowEndpointDict",
    "DataflowEndpointGroupIdResponse",
    "DataflowEndpointGroupIdResponseDict",
    "DataflowEndpointGroupRequest",
    "DataflowEndpointGroupRequestDict",
    "DataflowEndpointGroupV2Request",
    "DataflowEndpointGroupV2RequestDict",
    "DataflowEndpointListItem",
    "DataflowEndpointListItemDict",
    "DecodeConfig",
    "DecodeConfigDict",
    "DemodulationConfig",
    "DemodulationConfigDict",
    "DependencyException",
    "DependencyExceptionDict",
    "DependencyExceptionError",
    "DependencyExceptionErrorDict",
    "DescribeContactResponse",
    "DescribeContactResponseDict",
    "DescribeContactVersionResponse",
    "DescribeContactVersionResponseDict",
    "DescribeEphemerisResponse",
    "DescribeEphemerisResponseDict",
    "Destination",
    "DestinationDict",
    "DiscoveryData",
    "DiscoveryDataDict",
    "DownlinkAwsGroundStationAgentEndpoint",
    "DownlinkAwsGroundStationAgentEndpointDetails",
    "DownlinkAwsGroundStationAgentEndpointDetailsDict",
    "DownlinkAwsGroundStationAgentEndpointDict",
    "DownlinkConnectionDetails",
    "DownlinkConnectionDetailsDict",
    "DownlinkDataflowDetails",
    "DownlinkDataflowDetailsDict",
    "Eirp",
    "EirpDict",
    "Elevation",
    "ElevationDict",
    "EndpointDetails",
    "EndpointDetailsDict",
    "EphemeridesRequest",
    "EphemeridesRequestDict",
    "EphemerisData",
    "EphemerisDataDict",
    "EphemerisDescription",
    "EphemerisDescriptionDict",
    "EphemerisErrorReason",
    "EphemerisErrorReasonDict",
    "EphemerisFilter",
    "EphemerisFilterDict",
    "EphemerisIdResponse",
    "EphemerisIdResponseDict",
    "EphemerisItem",
    "EphemerisItemDict",
    "EphemerisMetaData",
    "EphemerisMetaDataDict",
    "EphemerisRequest",
    "EphemerisRequestDict",
    "EphemerisRequestUpdateEphemeris",
    "EphemerisRequestUpdateEphemerisDict",
    "EphemerisResponseData",
    "EphemerisResponseDataDict",
    "EphemerisTypeDescription",
    "EphemerisTypeDescriptionDict",
    "Frequency",
    "FrequencyBandwidth",
    "FrequencyBandwidthDict",
    "FrequencyDict",
    "GetAgentConfigurationResponse",
    "GetAgentConfigurationResponseDict",
    "GetAgentTaskResponseUrlResponse",
    "GetAgentTaskResponseUrlResponseDict",
    "GetConfigResponse",
    "GetConfigResponseDict",
    "GetDataflowEndpointGroupResponse",
    "GetDataflowEndpointGroupResponseDict",
    "GetMinuteUsageResponse",
    "GetMinuteUsageResponseDict",
    "GetMissionProfileResponse",
    "GetMissionProfileResponseDict",
    "GetSatelliteResponse",
    "GetSatelliteResponseDict",
    "GroundStationData",
    "GroundStationDataDict",
    "GroundStationReservationListItem",
    "GroundStationReservationListItemDict",
    "IntegerRange",
    "IntegerRangeDict",
    "InvalidParameterException",
    "InvalidParameterExceptionDict",
    "InvalidParameterExceptionError",
    "InvalidParameterExceptionErrorDict",
    "Iso8601TimeRange",
    "Iso8601TimeRangeDict",
    "KinesisDataStreamData",
    "KinesisDataStreamDataDict",
    "KmsKey",
    "KmsKeyDict",
    "ListAntennasResponse",
    "ListAntennasResponseDict",
    "ListConfigsResponse",
    "ListConfigsResponseDict",
    "ListContactVersionsResponse",
    "ListContactVersionsResponseDict",
    "ListContactsResponse",
    "ListContactsResponseDict",
    "ListDataflowEndpointGroupsResponse",
    "ListDataflowEndpointGroupsResponseDict",
    "ListEphemeridesResponse",
    "ListEphemeridesResponseDict",
    "ListGroundStationReservationsResponse",
    "ListGroundStationReservationsResponseDict",
    "ListGroundStationsResponse",
    "ListGroundStationsResponseDict",
    "ListMissionProfilesResponse",
    "ListMissionProfilesResponseDict",
    "ListSatellitesResponse",
    "ListSatellitesResponseDict",
    "ListTagsForResourceResponse",
    "ListTagsForResourceResponseDict",
    "MaintenanceReservationDetails",
    "MaintenanceReservationDetailsDict",
    "MinuteUsageRequest",
    "MinuteUsageRequestDict",
    "MissionProfileIdResponse",
    "MissionProfileIdResponseDict",
    "MissionProfileListItem",
    "MissionProfileListItemDict",
    "MissionprofileRequest",
    "MissionprofileRequestDict",
    "MissionprofileRequestUpdateMissionProfile",
    "MissionprofileRequestUpdateMissionProfileDict",
    "OemEphemeris",
    "OemEphemerisDict",
    "OemProgramTrackSettings",
    "OemProgramTrackSettingsDict",
    "ProgramTrackSettings",
    "ProgramTrackSettingsDict",
    "RangedConnectionDetails",
    "RangedConnectionDetailsDict",
    "RangedSocketAddress",
    "RangedSocketAddressDict",
    "RegisterAgentResponse",
    "RegisterAgentResponseDict",
    "ReservationDetails",
    "ReservationDetailsDict",
    "ResourceInUseException",
    "ResourceInUseExceptionDict",
    "ResourceInUseExceptionError",
    "ResourceInUseExceptionErrorDict",
    "ResourceLimitExceededException",
    "ResourceLimitExceededExceptionDict",
    "ResourceLimitExceededExceptionError",
    "ResourceLimitExceededExceptionErrorDict",
    "ResourceNotFoundException",
    "ResourceNotFoundExceptionDict",
    "ResourceNotFoundExceptionError",
    "ResourceNotFoundExceptionErrorDict",
    "S3Object",
    "S3ObjectDict",
    "S3RecordingConfig",
    "S3RecordingConfigDict",
    "S3RecordingDetails",
    "S3RecordingDetailsDict",
    "SatelliteListItem",
    "SatelliteListItemDict",
    "SecurityDetails",
    "SecurityDetailsDict",
    "ServiceQuotaExceededException",
    "ServiceQuotaExceededExceptionDict",
    "ServiceQuotaExceededExceptionError",
    "ServiceQuotaExceededExceptionErrorDict",
    "SocketAddress",
    "SocketAddressDict",
    "Source",
    "SourceDict",
    "SpectrumConfig",
    "SpectrumConfigDict",
    "TagsRequest",
    "TagsRequestDict",
    "TelemetrySinkConfig",
    "TelemetrySinkConfigDict",
    "TelemetrySinkData",
    "TelemetrySinkDataDict",
    "TimeAzEl",
    "TimeAzElDict",
    "TimeRange",
    "TimeRangeDict",
    "TleData",
    "TleDataDict",
    "TleEphemeris",
    "TleEphemerisDict",
    "TleProgramTrackSettings",
    "TleProgramTrackSettingsDict",
    "TrackingConfig",
    "TrackingConfigDict",
    "TrackingOverrides",
    "TrackingOverridesDict",
    "UpdateAgentStatusResponse",
    "UpdateAgentStatusResponseDict",
    "UpdateContactResponse",
    "UpdateContactResponseDict",
    "UplinkAwsGroundStationAgentEndpoint",
    "UplinkAwsGroundStationAgentEndpointDetails",
    "UplinkAwsGroundStationAgentEndpointDetailsDict",
    "UplinkAwsGroundStationAgentEndpointDict",
    "UplinkConnectionDetails",
    "UplinkConnectionDetailsDict",
    "UplinkDataflowDetails",
    "UplinkDataflowDetailsDict",
    "UplinkEchoConfig",
    "UplinkEchoConfigDict",
    "UplinkSpectrumConfig",
    "UplinkSpectrumConfigDict",
]
