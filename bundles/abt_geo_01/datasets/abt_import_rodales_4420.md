---
type: "Dataset"
title: "import_rodales_4420"
description: "Capa vectorial abt:import_rodales_4420 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_4420"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_4420)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4420/metadata.json"
    title: "Metadatos de abt:import_rodales_4420 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4420/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodales_4420"
    alt_label:
      - "abt:import_rodales_4420"
      - "geodatosbolivia_abt_geo_abt_import_rodales_4420"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_4420/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7824
      sha256: "4e20fd86e82b6d99ca6f2d6f5f700a006f0a07f6f2d81f68e443187b46fdf932"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_4420/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6089
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_4420/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17832
      sha256: "4afe10a9481ea7e156199b2dbcfd36bdebe5bfc806e7ec357eb779ede3442662"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4420/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4420/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4420/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.548572, -22.237794, -64.544121, -22.235943]
---

# import_rodales_4420

Capa vectorial abt:import_rodales_4420 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodales_4420`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodales_4420`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_4420)[^archive]
- **Fecha de archivado:** `2026-10-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.548572, -22.237794, -64.544121, -22.235943]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4420/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_4420) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_4420`).
[^metadata]: Metadatos de abt:import_rodales_4420 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4420/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4420/datapackage.json`).
