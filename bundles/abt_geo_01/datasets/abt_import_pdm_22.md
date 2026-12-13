---
type: "Dataset"
title: "import_pdm_22"
description: "Capa vectorial abt:import_pdm_22 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pdm_22"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pdm_22)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pdm_22/metadata.json"
    title: "Metadatos de abt:import_pdm_22 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pdm_22/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_pdm_22"
    alt_label:
      - "abt:import_pdm_22"
      - "geodatosbolivia_abt_geo_abt_import_pdm_22"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pdm_22/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54221514
      sha256: "aba771b5221bca074a686be38b6e23da11281feebcfc99cead822b1f8b4862ed"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pdm_22/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 193348628
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pdm_22/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 15160923
      sha256: "13d2c20e53c74bde7a711bdf7cf5491390d48e1a47a6b6a4c9acc2780e3580bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pdm_22/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pdm_22/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pdm_22/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.917074, -22.730241, -57.604395, -9.853865]
---

# import_pdm_22

Capa vectorial abt:import_pdm_22 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_pdm_22`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_pdm_22`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pdm_22)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 86149
- **Extensión WGS84:** `[-71.917074, -22.730241, -57.604395, -9.853865]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pdm_22/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pdm_22) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pdm_22`).
[^metadata]: Metadatos de abt:import_pdm_22 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pdm_22/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pdm_22/datapackage.json`).
