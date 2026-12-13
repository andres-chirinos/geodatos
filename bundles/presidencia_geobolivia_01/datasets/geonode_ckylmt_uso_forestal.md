---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Aptitud Uso Forestal_ Bolivia 2018"
description: "El mapa muestra la cobertura de aptitud de uso forestal del área de la Cuenca Katari y Lago Menor del Titicaca escala 1:250.000, son objetivos de uso forestal, mantener la superficie arbolada, la mejora y conservación de las masas autóctonas, promover la evolución progresiva hacia la vegetación cli…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_uso_forestal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_uso_forestal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_uso_forestal/metadata.json"
    title: "Metadatos de geonode:ckylmt_uso_forestal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_uso_forestal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Aptitud Uso Forestal_ Bolivia 2018"
    alt_label:
      - "geonode:ckylmt_uso_forestal"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_uso_forestal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_uso_forestal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2781783
      sha256: "12575da33e672cd49d0d06f68d4b8ec83c68fd8be2627a8d85fc777ccf081006"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_uso_forestal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6601911
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_uso_forestal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 841658
      sha256: "8c792f9abc37992727b4b46dd1678038b06d65fb8b247609c4060bff73b6cf8e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_uso_forestal/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_uso_forestal/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_uso_forestal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231266, -17.059176, -68.063673, -15.954724]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Aptitud Uso Forestal_ Bolivia 2018

El mapa muestra la cobertura de aptitud de uso forestal del área de la Cuenca Katari y Lago Menor del Titicaca escala 1:250.000, son objetivos de uso forestal, mantener la superficie arbolada, la mejora y conservación de las masas autóctonas, promover la evolución progresiva hacia la vegetación climácica. Información obtenida del Viceministerio de Recursos Hídrico y Riego a octubre del 2018.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_uso_forestal`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_uso_forestal`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_uso_forestal)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-69.231266, -17.059176, -68.063673, -15.954724]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_uso_forestal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_uso_forestal) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_uso_forestal`).
[^metadata]: Metadatos de geonode:ckylmt_uso_forestal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_uso_forestal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_uso_forestal/datapackage.json`).
