---
type: "Dataset"
title: "import_rodal_rembert_7447"
description: "Capa vectorial abt:import_rodal_rembert_7447 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_rembert_7447"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal_rembert_7447)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_rembert_7447/metadata.json"
    title: "Metadatos de abt:import_rodal_rembert_7447 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_rembert_7447/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodal_rembert_7447"
    alt_label:
      - "abt:import_rodal_rembert_7447"
      - "geodatosbolivia_abt_geo_abt_import_rodal_rembert_7447"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal_rembert_7447/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6816
      sha256: "c4a3eac1623d4b5441591d0435328941c9b0b6c4832c5bf8c25ee6f099c5da67"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal_rembert_7447/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3142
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_rembert_7447/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_rembert_7447/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_rembert_7447/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.588596, -17.871258, -65.585853, -17.868727]
---

# import_rodal_rembert_7447

Capa vectorial abt:import_rodal_rembert_7447 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodal_rembert_7447`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodal_rembert_7447`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_rembert_7447)[^archive]
- **Fecha de archivado:** `2026-12-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.588596, -17.871258, -65.585853, -17.868727]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_rembert_7447/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal_rembert_7447) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_rembert_7447`).
[^metadata]: Metadatos de abt:import_rodal_rembert_7447 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_rembert_7447/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_rembert_7447/datapackage.json`).
