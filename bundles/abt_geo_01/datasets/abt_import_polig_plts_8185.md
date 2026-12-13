---
type: "Dataset"
title: "import_polig_plts_8185"
description: "Capa vectorial abt:import_polig_plts_8185 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_polig_plts_8185"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_polig_plts_8185)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8185/metadata.json"
    title: "Metadatos de abt:import_polig_plts_8185 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8185/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_polig_plts_8185"
    alt_label:
      - "abt:import_polig_plts_8185"
      - "geodatosbolivia_abt_geo_abt_import_polig_plts_8185"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_polig_plts_8185/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10724
      sha256: "532fc311cd0b29bfaac89dc88a0e2ca644c21db25a4b69bff62590d050d1543c"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_polig_plts_8185/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11955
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8185/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8185/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8185/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.048101, -17.727623, -65.041739, -17.723412]
---

# import_polig_plts_8185

Capa vectorial abt:import_polig_plts_8185 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_polig_plts_8185`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_polig_plts_8185`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_polig_plts_8185)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-65.048101, -17.727623, -65.041739, -17.723412]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8185/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_polig_plts_8185) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_polig_plts_8185`).
[^metadata]: Metadatos de abt:import_polig_plts_8185 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8185/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_8185/datapackage.json`).
