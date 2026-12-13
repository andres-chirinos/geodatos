---
type: "Dataset"
title: "import_margarita_rodal_8361"
description: "Capa vectorial abt:import_margarita_rodal_8361 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_margarita_rodal_8361"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_margarita_rodal_8361)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_margarita_rodal_8361/metadata.json"
    title: "Metadatos de abt:import_margarita_rodal_8361 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_margarita_rodal_8361/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_margarita_rodal_8361"
    alt_label:
      - "abt:import_margarita_rodal_8361"
      - "geodatosbolivia_abt_geo_abt_import_margarita_rodal_8361"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_margarita_rodal_8361/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15928
      sha256: "b481fe949c6e9b15bebefddcb642499c01dc60d196cc023d7994b79bc07f8a7d"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_margarita_rodal_8361/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20304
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_margarita_rodal_8361/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_margarita_rodal_8361/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_margarita_rodal_8361/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.39995, -18.969336, -65.394328, -18.961253]
---

# import_margarita_rodal_8361

Capa vectorial abt:import_margarita_rodal_8361 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_margarita_rodal_8361`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_margarita_rodal_8361`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_margarita_rodal_8361)[^archive]
- **Fecha de archivado:** `2026-12-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.39995, -18.969336, -65.394328, -18.961253]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_margarita_rodal_8361/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_margarita_rodal_8361) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_margarita_rodal_8361`).
[^metadata]: Metadatos de abt:import_margarita_rodal_8361 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_margarita_rodal_8361/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_margarita_rodal_8361/datapackage.json`).
