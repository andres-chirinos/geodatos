---
type: "Dataset"
title: "inmueble_actividad_economica"
description: "Capa vectorial geosit:inmueble_actividad_economica de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_actividad_economica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_geosit_inmueble_actividad_economica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_actividad_economica/metadata.json"
    title: "Metadatos de geosit:inmueble_actividad_economica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_actividad_economica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "inmueble_actividad_economica"
    alt_label:
      - "geosit:inmueble_actividad_economica"
      - "geodatosbolivia_lapaz_sit_alt_geosit_inmueble_actividad_economica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_actividad_economica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3247004
      sha256: "9e90e017ee44528a163a72e6aa37509af7aa51c25acc1559550171bc92bbb08c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_actividad_economica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27825067
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_actividad_economica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 458551
      sha256: "b629ce84b8facbe664a021a365bb981e4f014b8c3e1a709087cb91da317639c5"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_actividad_economica/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_actividad_economica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_actividad_economica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170853, -16.637957, -67.657397, -15.606304]
---

# inmueble_actividad_economica

Capa vectorial geosit:inmueble_actividad_economica de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geosit:inmueble_actividad_economica`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_geosit_inmueble_actividad_economica`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_actividad_economica)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 61746
- **Extensión WGS84:** `[-68.170853, -16.637957, -67.657397, -15.606304]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_actividad_economica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_geosit_inmueble_actividad_economica) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_actividad_economica`).
[^metadata]: Metadatos de geosit:inmueble_actividad_economica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_actividad_economica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_actividad_economica/datapackage.json`).
