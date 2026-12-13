---
type: "Dataset"
title: "import_rodales_2_2368"
description: "Capa vectorial abt:import_rodales_2_2368 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_2_2368"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_2_2368)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_2_2368/metadata.json"
    title: "Metadatos de abt:import_rodales_2_2368 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_2_2368/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodales_2_2368"
    alt_label:
      - "abt:import_rodales_2_2368"
      - "geodatosbolivia_abt_geo_abt_import_rodales_2_2368"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_2_2368/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7159
      sha256: "e858d6d8d0f7ae83f3ad5dd22cfd03f744c2a6f2a8f18ab2dfa1bed4538d6aeb"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_2_2368/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5894
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_2_2368/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18788
      sha256: "d6b894ade4bfb8dd41ac3e83971c6d3d5f3fe15adcd6d2b128f3d5efcb0abea7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_2_2368/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_2_2368/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_2_2368/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.217022, -17.686263, -63.209827, -17.676643]
---

# import_rodales_2_2368

Capa vectorial abt:import_rodales_2_2368 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodales_2_2368`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodales_2_2368`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_2_2368)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-63.217022, -17.686263, -63.209827, -17.676643]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_2_2368/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_2_2368) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_2_2368`).
[^metadata]: Metadatos de abt:import_rodales_2_2368 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_2_2368/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_2_2368/datapackage.json`).
