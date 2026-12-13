---
type: "Dataset"
title: "import_shp_2_4_5_8054"
description: "Capa vectorial abt:import_shp_2_4_5_8054 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_2_4_5_8054"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shp_2_4_5_8054)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_2_4_5_8054/metadata.json"
    title: "Metadatos de abt:import_shp_2_4_5_8054 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_2_4_5_8054/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_shp_2_4_5_8054"
    alt_label:
      - "abt:import_shp_2_4_5_8054"
      - "geodatosbolivia_abt_geo_abt_import_shp_2_4_5_8054"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shp_2_4_5_8054/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6344
      sha256: "08850a755971f351ee2151f91e24b66ed1e523cc96443f32f2ba33b662e3ef13"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shp_2_4_5_8054/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3474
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_2_4_5_8054/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_2_4_5_8054/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_2_4_5_8054/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.620648, -17.271685, -64.612114, -17.270867]
---

# import_shp_2_4_5_8054

Capa vectorial abt:import_shp_2_4_5_8054 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_shp_2_4_5_8054`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_shp_2_4_5_8054`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_2_4_5_8054)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.620648, -17.271685, -64.612114, -17.270867]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_2_4_5_8054/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shp_2_4_5_8054) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_2_4_5_8054`).
[^metadata]: Metadatos de abt:import_shp_2_4_5_8054 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_2_4_5_8054/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_2_4_5_8054/datapackage.json`).
