---
type: "Dataset"
title: "import_pgmf_21"
description: "Capa vectorial abt:import_pgmf_21 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pgmf_21"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pgmf_21)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgmf_21/metadata.json"
    title: "Metadatos de abt:import_pgmf_21 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgmf_21/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_pgmf_21"
    alt_label:
      - "abt:import_pgmf_21"
      - "geodatosbolivia_abt_geo_abt_import_pgmf_21"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pgmf_21/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5702217
      sha256: "1814d8259650d87ea2328db65c3bd61076e2252e0555c2f9a49de2dfe5dba50c"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pgmf_21/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18824867
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pgmf_21/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1241613
      sha256: "3776acf1617250a3931494c08de81ceffed0338934105d883c4dd0261a2fc6ce"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgmf_21/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgmf_21/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgmf_21/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567822, -22.483456, -57.55972, -9.836915]
---

# import_pgmf_21

Capa vectorial abt:import_pgmf_21 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_pgmf_21`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_pgmf_21`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pgmf_21)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8220
- **Extensión WGS84:** `[-69.567822, -22.483456, -57.55972, -9.836915]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgmf_21/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pgmf_21) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pgmf_21`).
[^metadata]: Metadatos de abt:import_pgmf_21 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgmf_21/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pgmf_21/datapackage.json`).
