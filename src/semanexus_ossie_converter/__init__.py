# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.
# Modified for SemaNexus: public names and module layout.

"""Bidirectional Apache Ossie and SemaNexus converter."""

from .converter import (
    SemaNexusConversionError,
    convert_semanexus_to_embedded_ossie_ontology,
    convert_semanexus_to_ossie,
    convert_semanexus_to_ossie_ontology,
    convert_ossie_to_semanexus,
)
from .native_converter import MultiTableProjectionWarning

__all__ = [
    "SemaNexusConversionError",
    "MultiTableProjectionWarning",
    "convert_semanexus_to_embedded_ossie_ontology",
    "convert_semanexus_to_ossie",
    "convert_semanexus_to_ossie_ontology",
    "convert_ossie_to_semanexus",
]
