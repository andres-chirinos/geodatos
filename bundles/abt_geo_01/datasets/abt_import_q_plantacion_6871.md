---
type: "Dataset"
title: "import_q_plantacion_6871"
description: "Capa vectorial abt:import_q_plantacion_6871 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_q_plantacion_6871"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_q_plantacion_6871)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_plantacion_6871/metadata.json"
    title: "Metadatos de abt:import_q_plantacion_6871 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_plantacion_6871/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-27T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_q_plantacion_6871"
    alt_label:
      - "abt:import_q_plantacion_6871"
      - "geodatosbolivia_abt_geo_abt_import_q_plantacion_6871"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_q_plantacion_6871/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5893
      sha256: "cbf80a2d99f112e3ae1ebc615df2fabf62ddf8960f90a6cd0c3d67040748169a"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_q_plantacion_6871/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1277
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_plantacion_6871/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_plantacion_6871/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_plantacion_6871/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.558275, -17.480204, -65.557553, -17.479082]
---

# import_q_plantacion_6871

Capa vectorial abt:import_q_plantacion_6871 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_q_plantacion_6871`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_q_plantacion_6871`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_q_plantacion_6871)[^archive]
- **Fecha de archivado:** `2026-11-27`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.558275, -17.480204, -65.557553, -17.479082]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_plantacion_6871/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_q_plantacion_6871) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_q_plantacion_6871`).
[^metadata]: Metadatos de abt:import_q_plantacion_6871 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_plantacion_6871/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_q_plantacion_6871/datapackage.json`).
