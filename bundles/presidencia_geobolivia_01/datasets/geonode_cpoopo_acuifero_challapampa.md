---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Perímetro Acuífero Challapampa_ Bolivia"
description: "El mapa muestra las georreferenciación del área del acuífero de Challapampa de la Cuenca del Lago Poopó. Dato del Viceministerio de Recursos Hídricos y Riego a septiembre 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_acuifero_challapampa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_acuifero_challapampa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_acuifero_challapampa/metadata.json"
    title: "Metadatos de geonode:cpoopo_acuifero_challapampa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_acuifero_challapampa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Perímetro Acuífero Challapampa_ Bolivia"
    alt_label:
      - "geonode:cpoopo_acuifero_challapampa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_acuifero_challapampa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_acuifero_challapampa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13255
      sha256: "f3cdab8de2c3b4a025b45dcc1976850c15062a878ce5caf6aca89a4a953397fd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_acuifero_challapampa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21278
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_acuifero_challapampa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26147
      sha256: "37d26182a0b3b6cef5525f2638b52d4725fce5dbd8c383072bf89ce3bf410ee6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_acuifero_challapampa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_acuifero_challapampa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_acuifero_challapampa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.207592, -18.002774, -66.990356, -17.599109]
---

# Plan Director Cuenca Lago Poopó - Perímetro Acuífero Challapampa_ Bolivia

El mapa muestra las georreferenciación del área del acuífero de Challapampa de la Cuenca del Lago Poopó. Dato del Viceministerio de Recursos Hídricos y Riego a septiembre 2016.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_acuifero_challapampa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_acuifero_challapampa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_acuifero_challapampa)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.207592, -18.002774, -66.990356, -17.599109]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_acuifero_challapampa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_acuifero_challapampa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_acuifero_challapampa`).
[^metadata]: Metadatos de geonode:cpoopo_acuifero_challapampa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_acuifero_challapampa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_acuifero_challapampa/datapackage.json`).
