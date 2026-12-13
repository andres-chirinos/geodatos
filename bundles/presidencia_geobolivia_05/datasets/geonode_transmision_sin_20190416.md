---
type: "Dataset"
title: "Líneas de Transmisión SIN Bolivia 16 de Abril de 2019"
description: "El mapa muestra líneas de Transmisión y Subtrasmisión del Sistema Nacional Interconectado (SIN) de Bolivia, elaborado por el Viceministerio de Electricidad y Energías Alternativas, con datos del Comité Nacional de Despacho de Carga CNDC, para el 16 de Abril de 2019. Contiene información de ubicació…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20190416"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20190416)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20190416/metadata.json"
    title: "Metadatos de geonode:transmision_sin_20190416 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20190416/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de Transmisión SIN Bolivia 16 de Abril de 2019"
    alt_label:
      - "geonode:transmision_sin_20190416"
      - "geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20190416"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20190416/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 332560
      sha256: "57d043e3ec574b9c7ab32f6a9d4186085075f7896ed18e3191581a6f5f06cc14"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20190416/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 811625
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20190416/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 94702
      sha256: "7ba2ad5796bb477ebe988588a558d2d365d7d3b4040ae0140e233d93a35dfaf4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20190416/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20190416/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20190416/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.641788, -13.74719]
---

# Líneas de Transmisión SIN Bolivia 16 de Abril de 2019

El mapa muestra líneas de Transmisión y Subtrasmisión del Sistema Nacional Interconectado (SIN) de Bolivia, elaborado por el Viceministerio de Electricidad y Energías Alternativas, con datos del Comité Nacional de Despacho de Carga CNDC, para el 16 de Abril de 2019. Contiene información de ubicación, longitud, empresa a cargo, Sistema Troncal Interconectado STI.

## Ficha técnica

- **Capa original:** `geonode:transmision_sin_20190416`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20190416`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20190416)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 256
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.641788, -13.74719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20190416/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20190416) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transmision_sin_20190416`).
[^metadata]: Metadatos de geonode:transmision_sin_20190416 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20190416/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transmision_sin_20190416/datapackage.json`).
