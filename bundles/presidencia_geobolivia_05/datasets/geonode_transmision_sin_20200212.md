---
type: "Dataset"
title: "Líneas de Transmisión SIN Bolivia 2 de Febrero de 2020"
description: "El mapa muestra las líneas de Transmisión y Subtrasmisión del Sistema Nacional Interconectado SIN de Bolivia, elaborado por el Viceministerio de Electricidad y Energías Alternativas, con datos del Comité Nacional de Despacho de Carga CNDC, para el 2 de Febrero de 2020. Contiene información de ubica…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20200212"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20200212)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20200212/metadata.json"
    title: "Metadatos de geonode:transmision_sin_20200212 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20200212/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de Transmisión SIN Bolivia 2 de Febrero de 2020"
    alt_label:
      - "geonode:transmision_sin_20200212"
      - "geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20200212"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20200212/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 337918
      sha256: "c0952da7d7e581c392bc603dc327d0a7d8bdc0bafca5ebe7ba3f145a3234bd18"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20200212/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 833996
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20200212/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100839
      sha256: "cacd84dd3424a6f061f4263785764a668e6ae1bdeb9af45e48dc5d3fe1f05361"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20200212/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20200212/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20200212/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.641788, -13.74719]
---

# Líneas de Transmisión SIN Bolivia 2 de Febrero de 2020

El mapa muestra las líneas de Transmisión y Subtrasmisión del Sistema Nacional Interconectado SIN de Bolivia, elaborado por el Viceministerio de Electricidad  y Energías Alternativas, con datos del Comité Nacional de Despacho de Carga CNDC, para el 2 de Febrero de 2020. Contiene información de ubicación, longitud, empresa a cargo, Sistema Troncal Interconectado STI.

## Ficha técnica

- **Capa original:** `geonode:transmision_sin_20200212`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20200212`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20200212)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 260
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.641788, -13.74719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20200212/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20200212) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20200212`).
[^metadata]: Metadatos de geonode:transmision_sin_20200212 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20200212/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20200212/datapackage.json`).
