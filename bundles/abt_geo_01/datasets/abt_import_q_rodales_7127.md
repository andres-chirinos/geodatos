---
type: "Dataset"
title: "import_q_rodales_7127"
description: "Capa vectorial abt:import_q_rodales_7127 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_q_rodales_7127"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_q_rodales_7127)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7127/metadata.json"
    title: "Metadatos de abt:import_q_rodales_7127 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7127/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-02T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_q_rodales_7127"
    alt_label:
      - "abt:import_q_rodales_7127"
      - "geodatosbolivia_abt_geo_abt_import_q_rodales_7127"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_q_rodales_7127/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8039
      sha256: "752124db727af61f014526d2ab5924230ca2d5e5064aaadae8690fc42031d089"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_q_rodales_7127/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6050
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7127/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7127/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7127/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.554721, -17.483309, -65.552533, -17.479913]
---

# import_q_rodales_7127

Capa vectorial abt:import_q_rodales_7127 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_q_rodales_7127`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_q_rodales_7127`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_q_rodales_7127)[^archive]
- **Fecha de archivado:** `2026-12-02`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-65.554721, -17.483309, -65.552533, -17.479913]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7127/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_q_rodales_7127) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_q_rodales_7127`).
[^metadata]: Metadatos de abt:import_q_rodales_7127 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7127/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7127/datapackage.json`).
