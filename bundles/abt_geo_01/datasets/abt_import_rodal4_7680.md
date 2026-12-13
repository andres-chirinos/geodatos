---
type: "Dataset"
title: "import_rodal4_7680"
description: "Capa vectorial abt:import_rodal4_7680 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal4_7680"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal4_7680)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal4_7680/metadata.json"
    title: "Metadatos de abt:import_rodal4_7680 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal4_7680/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodal4_7680"
    alt_label:
      - "abt:import_rodal4_7680"
      - "geodatosbolivia_abt_geo_abt_import_rodal4_7680"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal4_7680/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9572
      sha256: "306e23546a3aa070f44ca1a5f7a16fdbbeba38c2f235dfc25e72ecdc58c643aa"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal4_7680/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10855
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal4_7680/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal4_7680/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal4_7680/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.542286, -17.660326, -66.536391, -17.648772]
---

# import_rodal4_7680

Capa vectorial abt:import_rodal4_7680 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodal4_7680`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodal4_7680`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal4_7680)[^archive]
- **Fecha de archivado:** `2026-12-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-66.542286, -17.660326, -66.536391, -17.648772]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal4_7680/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal4_7680) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal4_7680`).
[^metadata]: Metadatos de abt:import_rodal4_7680 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal4_7680/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal4_7680/datapackage.json`).
