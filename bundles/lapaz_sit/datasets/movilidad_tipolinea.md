---
type: "Dataset"
title: "tipoLinea"
description: "Capa vectorial movilidad:tipoLinea de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_tipolinea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_movilidad_tipolinea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipolinea/metadata.json"
    title: "Metadatos de movilidad:tipoLinea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipolinea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "tipoLinea"
    alt_label:
      - "movilidad:tipoLinea"
      - "geodatosbolivia_lapaz_sit_movilidad_tipolinea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_tipolinea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4107
      sha256: "9e9e202a474cedb3b226fd16840db4e409e373b992c9a014d36ac8f2ea9eae20"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_tipolinea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4041
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_tipolinea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17782
      sha256: "ef714156098f434d1250b9b21b44b3778222623ae7790ec54f74868d411deeb7"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipolinea/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipolinea/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipolinea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.140134, -16.496571, -68.122125, -16.482492]
---

# tipoLinea

Capa vectorial movilidad:tipoLinea de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `movilidad:tipoLinea`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_movilidad_tipolinea`](https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_tipolinea)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.140134, -16.496571, -68.122125, -16.482492]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipolinea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_movilidad_tipolinea) (`https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_tipolinea`).
[^metadata]: Metadatos de movilidad:tipoLinea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipolinea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipolinea/datapackage.json`).
