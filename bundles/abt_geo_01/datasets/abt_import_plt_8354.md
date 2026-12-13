---
type: "Dataset"
title: "import_plt_8354"
description: "Capa vectorial abt:import_plt_8354 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plt_8354"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_plt_8354)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plt_8354/metadata.json"
    title: "Metadatos de abt:import_plt_8354 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plt_8354/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_plt_8354"
    alt_label:
      - "abt:import_plt_8354"
      - "geodatosbolivia_abt_geo_abt_import_plt_8354"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_plt_8354/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5731
      sha256: "1e2d5d89be1329ee695023a2232536a9ac8446e230655e588fc9cd13ff29f1c3"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_plt_8354/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1345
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plt_8354/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plt_8354/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plt_8354/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.719602, -17.703969, -65.717673, -17.702258]
---

# import_plt_8354

Capa vectorial abt:import_plt_8354 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_plt_8354`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_plt_8354`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plt_8354)[^archive]
- **Fecha de archivado:** `2026-12-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.719602, -17.703969, -65.717673, -17.702258]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plt_8354/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_plt_8354) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plt_8354`).
[^metadata]: Metadatos de abt:import_plt_8354 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plt_8354/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plt_8354/datapackage.json`).
