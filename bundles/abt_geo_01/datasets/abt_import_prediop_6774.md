---
type: "Dataset"
title: "import_prediop_6774"
description: "Capa vectorial abt:import_prediop_6774 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_prediop_6774"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_prediop_6774)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediop_6774/metadata.json"
    title: "Metadatos de abt:import_prediop_6774 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediop_6774/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-27T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_prediop_6774"
    alt_label:
      - "abt:import_prediop_6774"
      - "geodatosbolivia_abt_geo_abt_import_prediop_6774"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_prediop_6774/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10725
      sha256: "a7ddd537ed975e9c91c6340b1465c882c3ff71ad2fc48314028d7f5a8a219cd6"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_prediop_6774/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2064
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediop_6774/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediop_6774/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediop_6774/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.579853, -17.709338, -63.568342, -17.6909]
---

# import_prediop_6774

Capa vectorial abt:import_prediop_6774 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_prediop_6774`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_prediop_6774`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_prediop_6774)[^archive]
- **Fecha de archivado:** `2026-11-27`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.579853, -17.709338, -63.568342, -17.6909]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediop_6774/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_prediop_6774) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_prediop_6774`).
[^metadata]: Metadatos de abt:import_prediop_6774 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediop_6774/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediop_6774/datapackage.json`).
