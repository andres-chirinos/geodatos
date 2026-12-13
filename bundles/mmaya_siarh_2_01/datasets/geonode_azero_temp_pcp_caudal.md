---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - Precipitación, Temperatura y Caudal"
description: "PDCRA (Plan Director Cuenca Río Azero). Nuestra las características de precipitación, temperatura y caudal. Esta información se encuentra en la geodatabase consolidada por el MMAyA a través de su unidad SIG, corresponde a datos de precipitación , temperatura y caudal de la Cuenca Azero.."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_temp_pcp_caudal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_temp_pcp_caudal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_temp_pcp_caudal/metadata.json"
    title: "Metadatos de geonode:azero_temp_pcp_caudal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_temp_pcp_caudal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - Precipitación, Temperatura y Caudal"
    alt_label:
      - "geonode:azero_temp_pcp_caudal"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_temp_pcp_caudal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_temp_pcp_caudal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1305678
      sha256: "838f5849c699e84fab33bf6e3623d448ded1f2c36288a5f0df22d4861ec9e2f1"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_temp_pcp_caudal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4149472
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_temp_pcp_caudal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 130860
      sha256: "61dba6e4013619b8230d334673e0042ea1e8187d095bc342f0912d6df1d1916f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_temp_pcp_caudal/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_temp_pcp_caudal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_temp_pcp_caudal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.691254, -20.100009, -63.900191, -18.977482]
---

# Plan Director Cuenca Río Azero - Precipitación, Temperatura y Caudal

PDCRA (Plan Director Cuenca Río Azero). Nuestra las características de precipitación, temperatura y caudal. Esta información se encuentra en la geodatabase consolidada por el MMAyA a través de su unidad SIG, corresponde a datos de precipitación , temperatura y caudal de la Cuenca Azero..

## Ficha técnica

- **Capa original:** `geonode:azero_temp_pcp_caudal`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_temp_pcp_caudal`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_temp_pcp_caudal)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-64.691254, -20.100009, -63.900191, -18.977482]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_temp_pcp_caudal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_temp_pcp_caudal) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_temp_pcp_caudal`).
[^metadata]: Metadatos de geonode:azero_temp_pcp_caudal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_temp_pcp_caudal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_temp_pcp_caudal/datapackage.json`).
