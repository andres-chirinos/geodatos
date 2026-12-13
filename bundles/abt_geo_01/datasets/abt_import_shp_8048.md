---
type: "Dataset"
title: "import_shp_8048"
description: "Capa vectorial abt:import_shp_8048 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_8048"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shp_8048)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_8048/metadata.json"
    title: "Metadatos de abt:import_shp_8048 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_8048/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_shp_8048"
    alt_label:
      - "abt:import_shp_8048"
      - "geodatosbolivia_abt_geo_abt_import_shp_8048"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shp_8048/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6492
      sha256: "a697086007fae941a2dae1ef8a964204b81cbfe7b3100b83fb4fd01e145c0690"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shp_8048/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1381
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_8048/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_8048/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_8048/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.612707, -17.271685, -64.612114, -17.270867]
---

# import_shp_8048

Capa vectorial abt:import_shp_8048 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_shp_8048`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_shp_8048`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_8048)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.612707, -17.271685, -64.612114, -17.270867]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_8048/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shp_8048) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_8048`).
[^metadata]: Metadatos de abt:import_shp_8048 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_8048/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_8048/datapackage.json`).
