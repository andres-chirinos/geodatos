---
type: "Dataset"
title: "Plan Director Cuenca Río Arque y Tapacarí - Límite Cuenca_ Bolivia"
description: "El mapa muestra el límite del área de intervención de la Cuenca del Río Arque y Tapacarí ubicada en los Departamentos de Cochabamba, Potosí y parte de Oruro, con una superficie aproximada de 3.185 Km2. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_limite"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_limite)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_limite/metadata.json"
    title: "Metadatos de geonode:crioarque_tapacari_limite en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_limite/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Arque y Tapacarí - Límite Cuenca_ Bolivia"
    alt_label:
      - "geonode:crioarque_tapacari_limite"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_limite"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_limite/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 195928
      sha256: "cf251b10750e781c2dd1aebb3657bf2c4b97f3e38f96a91a1fa1ec1afcc76f83"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_limite/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 412332
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_limite/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 59443
      sha256: "b692467d5c7b471199d8793d2bfce200aab4ed3c2220ca05c6749b259d49fb55"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_limite/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_limite/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_limite/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.892401, -18.276694, -66.166966, -17.368706]
---

# Plan Director Cuenca Río Arque y Tapacarí - Límite Cuenca_ Bolivia

El mapa muestra el límite del área de intervención de la Cuenca del Río Arque y Tapacarí ubicada en los Departamentos de Cochabamba, Potosí y parte de Oruro, con una superficie aproximada de 3.185 Km2. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:crioarque_tapacari_limite`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_limite`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_limite)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-66.892401, -18.276694, -66.166966, -17.368706]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_limite/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_limite) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_limite`).
[^metadata]: Metadatos de geonode:crioarque_tapacari_limite en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_limite/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_limite/datapackage.json`).
