---
type: "Dataset"
title: "import_pol_predio_5477"
description: "Capa vectorial abt:import_pol_predio_5477 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pol_predio_5477"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pol_predio_5477)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5477/metadata.json"
    title: "Metadatos de abt:import_pol_predio_5477 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5477/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-11T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_pol_predio_5477"
    alt_label:
      - "abt:import_pol_predio_5477"
      - "geodatosbolivia_abt_geo_abt_import_pol_predio_5477"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pol_predio_5477/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7684
      sha256: "ebd13c56096fabc7b03ea5893e4337f34879b97ec0435bff2a1d5f3a0d4a4107"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pol_predio_5477/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2276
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5477/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5477/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5477/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.641025, -17.85635, -65.637764, -17.850121]
---

# import_pol_predio_5477

Capa vectorial abt:import_pol_predio_5477 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_pol_predio_5477`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_pol_predio_5477`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pol_predio_5477)[^archive]
- **Fecha de archivado:** `2026-11-11`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.641025, -17.85635, -65.637764, -17.850121]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5477/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pol_predio_5477) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pol_predio_5477`).
[^metadata]: Metadatos de abt:import_pol_predio_5477 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5477/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5477/datapackage.json`).
