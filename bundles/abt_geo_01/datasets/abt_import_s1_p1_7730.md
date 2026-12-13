---
type: "Dataset"
title: "import_s1_p1_7730"
description: "Capa vectorial abt:import_s1_p1_7730 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_s1_p1_7730"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_s1_p1_7730)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_s1_p1_7730/metadata.json"
    title: "Metadatos de abt:import_s1_p1_7730 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_s1_p1_7730/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_s1_p1_7730"
    alt_label:
      - "abt:import_s1_p1_7730"
      - "geodatosbolivia_abt_geo_abt_import_s1_p1_7730"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_s1_p1_7730/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7540
      sha256: "7b07cd1da6d68c3a4e99883dd3e8bbcd36a7aa92794b330efe79c531225d3468"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_s1_p1_7730/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1582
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_s1_p1_7730/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_s1_p1_7730/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_s1_p1_7730/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.137332, -17.354854, -64.136569, -17.353933]
---

# import_s1_p1_7730

Capa vectorial abt:import_s1_p1_7730 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_s1_p1_7730`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_s1_p1_7730`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_s1_p1_7730)[^archive]
- **Fecha de archivado:** `2026-12-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.137332, -17.354854, -64.136569, -17.353933]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_s1_p1_7730/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_s1_p1_7730) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_s1_p1_7730`).
[^metadata]: Metadatos de abt:import_s1_p1_7730 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_s1_p1_7730/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_s1_p1_7730/datapackage.json`).
