---
type: "Dataset"
title: "Líneas de Transmisión SIN Bolivia 5 de Mayo de 2021"
description: "El mapa muestra las líneas de Transmisión y Subtrasmisión del Sistema Nacional Interconectado SIN de Bolivia, elaborado por el Viceministerio de Electricidad y Energías Alternativas, con datos del Comité Nacional de Despacho de Carga CNDC, para el 5 de Mayo de 2021. Contiene información de ubicació…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20210505"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20210505)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20210505/metadata.json"
    title: "Metadatos de geonode:transmision_sin_20210505 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20210505/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de Transmisión SIN Bolivia 5 de Mayo de 2021"
    alt_label:
      - "geonode:transmision_sin_20210505"
      - "geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20210505"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20210505/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 356167
      sha256: "a129bba991dd509c49b6078fcff29f9552c6f94936a2f454dac26662a10ba46e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20210505/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 875382
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20210505/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 101194
      sha256: "b81c35a1c4df795faf23fd1f569180ab4963cd18ec66102be88153618b783f34"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20210505/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20210505/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20210505/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.518619, -13.74719]
---

# Líneas de Transmisión SIN Bolivia 5 de Mayo de 2021

El mapa muestra las líneas de Transmisión y Subtrasmisión del Sistema Nacional Interconectado SIN de Bolivia, elaborado por el Viceministerio de Electricidad y Energías Alternativas, con datos del Comité Nacional de Despacho de Carga CNDC, para el 5 de Mayo de 2021. Contiene información de ubicación, longitud, empresa a cargo, Sistema Troncal Interconectado STI.

## Ficha técnica

- **Capa original:** `geonode:transmision_sin_20210505`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20210505`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20210505)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 267
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.518619, -13.74719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20210505/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20210505) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20210505`).
[^metadata]: Metadatos de geonode:transmision_sin_20210505 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20210505/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20210505/datapackage.json`).
