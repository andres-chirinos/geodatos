---
type: "Dataset"
title: "import_shp_s1p1_7710"
description: "Capa vectorial abt:import_shp_s1p1_7710 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_s1p1_7710"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shp_s1p1_7710)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s1p1_7710/metadata.json"
    title: "Metadatos de abt:import_shp_s1p1_7710 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s1p1_7710/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_shp_s1p1_7710"
    alt_label:
      - "abt:import_shp_s1p1_7710"
      - "geodatosbolivia_abt_geo_abt_import_shp_s1p1_7710"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shp_s1p1_7710/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5806
      sha256: "caf790f6f23c2a93743e0f27bbe02d3f272fb35296437690577e4d8e0ea40544"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shp_s1p1_7710/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1295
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s1p1_7710/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s1p1_7710/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s1p1_7710/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.903795, -17.348889, -63.902538, -17.347433]
---

# import_shp_s1p1_7710

Capa vectorial abt:import_shp_s1p1_7710 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_shp_s1p1_7710`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_shp_s1p1_7710`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_s1p1_7710)[^archive]
- **Fecha de archivado:** `2026-12-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.903795, -17.348889, -63.902538, -17.347433]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s1p1_7710/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shp_s1p1_7710) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shp_s1p1_7710`).
[^metadata]: Metadatos de abt:import_shp_s1p1_7710 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s1p1_7710/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shp_s1p1_7710/datapackage.json`).
