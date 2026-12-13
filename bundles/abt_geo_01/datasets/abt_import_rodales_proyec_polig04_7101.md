---
type: "Dataset"
title: "import_rodales_proyec_polig04_7101"
description: "Capa vectorial abt:import_rodales_proyec_polig04_7101 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_proyec_polig04_7101"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_proyec_polig04_7101)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_proyec_polig04_7101/metadata.json"
    title: "Metadatos de abt:import_rodales_proyec_polig04_7101 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_proyec_polig04_7101/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodales_proyec_polig04_7101"
    alt_label:
      - "abt:import_rodales_proyec_polig04_7101"
      - "geodatosbolivia_abt_geo_abt_import_rodales_proyec_polig04_7101"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_proyec_polig04_7101/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6601
      sha256: "7406a9c4e4555505cca258685d25e03ce198822e1aa60046c65f6ee2e2913b03"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_proyec_polig04_7101/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3604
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_proyec_polig04_7101/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_proyec_polig04_7101/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_proyec_polig04_7101/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.44627, -17.130273, -64.436408, -17.120473]
---

# import_rodales_proyec_polig04_7101

Capa vectorial abt:import_rodales_proyec_polig04_7101 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodales_proyec_polig04_7101`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodales_proyec_polig04_7101`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_proyec_polig04_7101)[^archive]
- **Fecha de archivado:** `2026-11-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.44627, -17.130273, -64.436408, -17.120473]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_proyec_polig04_7101/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_proyec_polig04_7101) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_proyec_polig04_7101`).
[^metadata]: Metadatos de abt:import_rodales_proyec_polig04_7101 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_proyec_polig04_7101/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_proyec_polig04_7101/datapackage.json`).
