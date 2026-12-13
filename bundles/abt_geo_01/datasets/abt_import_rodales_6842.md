---
type: "Dataset"
title: "import_rodales_6842"
description: "Capa vectorial abt:import_rodales_6842 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_6842"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_6842)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6842/metadata.json"
    title: "Metadatos de abt:import_rodales_6842 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6842/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-27T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodales_6842"
    alt_label:
      - "abt:import_rodales_6842"
      - "geodatosbolivia_abt_geo_abt_import_rodales_6842"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_6842/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7558
      sha256: "b5d2f46605b80023cff10da1117d7c8f6c24d7aad9d38a6dd69dcb1fa8b0fd28"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_6842/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4330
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6842/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6842/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6842/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.468799, -17.72361, -65.465883, -17.721703]
---

# import_rodales_6842

Capa vectorial abt:import_rodales_6842 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodales_6842`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodales_6842`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_6842)[^archive]
- **Fecha de archivado:** `2026-11-27`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-65.468799, -17.72361, -65.465883, -17.721703]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6842/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_6842) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_6842`).
[^metadata]: Metadatos de abt:import_rodales_6842 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6842/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6842/datapackage.json`).
