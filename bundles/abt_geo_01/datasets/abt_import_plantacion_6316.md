---
type: "Dataset"
title: "import_plantacion_6316"
description: "Capa vectorial abt:import_plantacion_6316 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plantacion_6316"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_plantacion_6316)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6316/metadata.json"
    title: "Metadatos de abt:import_plantacion_6316 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6316/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_plantacion_6316"
    alt_label:
      - "abt:import_plantacion_6316"
      - "geodatosbolivia_abt_geo_abt_import_plantacion_6316"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_plantacion_6316/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10469
      sha256: "1514121ce2b0f1ae2966b6e6e106c0d6e5275c1e9a684d0d486bcccf860c0535"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_plantacion_6316/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26479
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6316/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6316/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6316/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.845291, -17.114223, -64.840746, -17.111986]
---

# import_plantacion_6316

Capa vectorial abt:import_plantacion_6316 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_plantacion_6316`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_plantacion_6316`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plantacion_6316)[^archive]
- **Fecha de archivado:** `2026-11-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-64.845291, -17.114223, -64.840746, -17.111986]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6316/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_plantacion_6316) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plantacion_6316`).
[^metadata]: Metadatos de abt:import_plantacion_6316 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6316/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6316/datapackage.json`).
