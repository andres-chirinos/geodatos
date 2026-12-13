---
type: "Dataset"
title: "desarrollo"
description: "Capa vectorial proyectoRiego:desarrollo de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdpyep_sitap"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_proyectoriego_desarrollo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_proyectoriego_desarrollo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_desarrollo/metadata.json"
    title: "Metadatos de proyectoRiego:desarrollo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_desarrollo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "desarrollo"
    alt_label:
      - "proyectoRiego:desarrollo"
      - "geodatosbolivia_mdpyep_sitap_proyectoriego_desarrollo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_proyectoriego_desarrollo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6650
      sha256: "eabd28beee013729fa3ca10de16fdf77642caa6d013c227500387d6fcf7cc278"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_proyectoriego_desarrollo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10972
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_proyectoriego_desarrollo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24010
      sha256: "6854e13abf9bee5144fdb0695c1af136effcdbcfcd19ed66e0ce7e7c2907a9b1"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdpyep_sitap.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_desarrollo/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_desarrollo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_desarrollo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.493967, -21.740278, -63.611389, -16.181096]
---

# desarrollo

Capa vectorial proyectoRiego:desarrollo de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `proyectoRiego:desarrollo`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_proyectoriego_desarrollo`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_proyectoriego_desarrollo)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:404000`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-68.493967, -21.740278, -63.611389, -16.181096]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_desarrollo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_proyectoriego_desarrollo) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_proyectoriego_desarrollo`).
[^metadata]: Metadatos de proyectoRiego:desarrollo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_desarrollo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/proyectoriego_desarrollo/datapackage.json`).
