---
type: "Dataset"
title: "import_pol_predio_5481"
description: "Capa vectorial abt:import_pol_predio_5481 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pol_predio_5481"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pol_predio_5481)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5481/metadata.json"
    title: "Metadatos de abt:import_pol_predio_5481 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5481/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-11T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_pol_predio_5481"
    alt_label:
      - "abt:import_pol_predio_5481"
      - "geodatosbolivia_abt_geo_abt_import_pol_predio_5481"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pol_predio_5481/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8114
      sha256: "eb8b351940dc787deaf9eea44a97f517ff6d103038a7566a06381110944a577e"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pol_predio_5481/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2348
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5481/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5481/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5481/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.641025, -17.85635, -65.637764, -17.850121]
---

# import_pol_predio_5481

Capa vectorial abt:import_pol_predio_5481 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_pol_predio_5481`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_pol_predio_5481`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pol_predio_5481)[^archive]
- **Fecha de archivado:** `2026-11-11`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.641025, -17.85635, -65.637764, -17.850121]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5481/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pol_predio_5481) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pol_predio_5481`).
[^metadata]: Metadatos de abt:import_pol_predio_5481 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5481/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_predio_5481/datapackage.json`).
