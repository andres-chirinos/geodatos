---
type: "Dataset"
title: "import_q_rodales_7125"
description: "Capa vectorial abt:import_q_rodales_7125 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_q_rodales_7125"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_q_rodales_7125)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7125/metadata.json"
    title: "Metadatos de abt:import_q_rodales_7125 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7125/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-02T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_q_rodales_7125"
    alt_label:
      - "abt:import_q_rodales_7125"
      - "geodatosbolivia_abt_geo_abt_import_q_rodales_7125"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_q_rodales_7125/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7513
      sha256: "427959d2fe7292b4f4b17ee595926fd8343c82662052233138b63f48abdfd703"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_q_rodales_7125/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5817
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7125/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7125/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7125/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.554721, -17.483309, -65.552533, -17.479913]
---

# import_q_rodales_7125

Capa vectorial abt:import_q_rodales_7125 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_q_rodales_7125`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_q_rodales_7125`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_q_rodales_7125)[^archive]
- **Fecha de archivado:** `2026-12-02`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-65.554721, -17.483309, -65.552533, -17.479913]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7125/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_q_rodales_7125) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_q_rodales_7125`).
[^metadata]: Metadatos de abt:import_q_rodales_7125 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7125/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_rodales_7125/datapackage.json`).
