---
type: "Dataset"
title: "Puentes, tuneles, pasos a nivel"
description: "Ubicación de Puentes, túneles, pasos a nivel en el Municipio de La Paz"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_puentes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_puentes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puentes/metadata.json"
    title: "Metadatos de sit:puentes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puentes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puentes, tuneles, pasos a nivel"
    alt_label:
      - "sit:puentes"
      - "geodatosbolivia_lapaz_sit_alt_sit_puentes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_puentes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16787
      sha256: "5ffb5e0c486b0bc74b5f199a1b4ed5ea4c4e329bc73b87474ebfffd28fb4e168"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_puentes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 87611
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_puentes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30576
      sha256: "b0e1bfe2c2bc63a375820303f74bbe5153d9f3982ca476cf5303e526a67c2651"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puentes/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puentes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puentes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165647, -16.601367, -67.983537, -16.054665]
---

# Puentes, tuneles, pasos a nivel

Ubicación de Puentes, túneles, pasos a nivel en el Municipio de La Paz

## Ficha técnica

- **Capa original:** `sit:puentes`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_puentes`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_puentes)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 190
- **Extensión WGS84:** `[-68.165647, -16.601367, -67.983537, -16.054665]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puentes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_puentes) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_puentes`).
[^metadata]: Metadatos de sit:puentes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puentes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puentes/datapackage.json`).
