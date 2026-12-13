---
type: "Dataset"
title: "import_polig_plts_7892"
description: "Capa vectorial abt:import_polig_plts_7892 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_polig_plts_7892"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_polig_plts_7892)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_7892/metadata.json"
    title: "Metadatos de abt:import_polig_plts_7892 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_7892/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_polig_plts_7892"
    alt_label:
      - "abt:import_polig_plts_7892"
      - "geodatosbolivia_abt_geo_abt_import_polig_plts_7892"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_polig_plts_7892/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6615
      sha256: "501cf0b92584143579b25e8e7db628adbca9f665e6309c28f51b541ef3e41ec0"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_polig_plts_7892/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2660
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_7892/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_7892/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_7892/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.975877, -17.69591, -64.974756, -17.693557]
---

# import_polig_plts_7892

Capa vectorial abt:import_polig_plts_7892 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_polig_plts_7892`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_polig_plts_7892`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_polig_plts_7892)[^archive]
- **Fecha de archivado:** `2026-12-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.975877, -17.69591, -64.974756, -17.693557]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_7892/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_polig_plts_7892) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_polig_plts_7892`).
[^metadata]: Metadatos de abt:import_polig_plts_7892 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_7892/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_polig_plts_7892/datapackage.json`).
