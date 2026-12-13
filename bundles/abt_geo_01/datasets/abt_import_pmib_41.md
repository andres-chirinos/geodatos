---
type: "Dataset"
title: "import_pmib_41"
description: "Capa vectorial abt:import_pmib_41 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pmib_41"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pmib_41)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pmib_41/metadata.json"
    title: "Metadatos de abt:import_pmib_41 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pmib_41/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_pmib_41"
    alt_label:
      - "abt:import_pmib_41"
      - "geodatosbolivia_abt_geo_abt_import_pmib_41"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pmib_41/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 738451
      sha256: "a7a5f2f04a62d2f81e941caf72f793aa78d2451e0b27be702b7701fb448a2748"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pmib_41/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1531099
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pmib_41/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50151
      sha256: "6ebfb0ffc1b18f1321ab19916ed5303cda2da22734ffbc847d93563b2e1cb916"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pmib_41/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pmib_41/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pmib_41/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.155606, -21.882547, -59.102066, -10.640756]
---

# import_pmib_41

Capa vectorial abt:import_pmib_41 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_pmib_41`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_pmib_41`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pmib_41)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 48
- **Extensión WGS84:** `[-69.155606, -21.882547, -59.102066, -10.640756]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pmib_41/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pmib_41) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pmib_41`).
[^metadata]: Metadatos de abt:import_pmib_41 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pmib_41/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pmib_41/datapackage.json`).
