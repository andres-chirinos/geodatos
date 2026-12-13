---
type: "Dataset"
title: "Etiquetas zonas guia urbana"
description: "Etiquetas de las zonas de la guia urbana 2016"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016_label"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016_label)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016_label/metadata.json"
    title: "Metadatos de sit:zonasgu2016_label en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016_label/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Etiquetas zonas guia urbana"
    alt_label:
      - "sit:zonasgu2016_label"
      - "geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016_label"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016_label/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10296
      sha256: "f0e422d5c22f960ad0ab25fff85fec860f69c6f7cab77f8c35471aa23f47ab36"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016_label/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36326
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016_label/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24442
      sha256: "e48ad997fa3f507c6d900d9783b175f3908b37cdee052b7d1a1b375324d8f1fb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016_label/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016_label/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016_label/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167767, -16.603129, -68.026317, -16.440304]
---

# Etiquetas zonas guia urbana

Etiquetas de las zonas de la guia urbana 2016

## Ficha técnica

- **Capa original:** `sit:zonasgu2016_label`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016_label`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016_label)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 187
- **Extensión WGS84:** `[-68.167767, -16.603129, -68.026317, -16.440304]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016_label/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016_label) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016_label`).
[^metadata]: Metadatos de sit:zonasgu2016_label en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016_label/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016_label/datapackage.json`).
