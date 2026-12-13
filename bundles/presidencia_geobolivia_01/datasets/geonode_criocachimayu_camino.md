---
type: "Dataset"
title: "Plan Director Cuenca Río Cachimayu – Caminos_ Bolivia"
description: "El mapa muestra los caminos que existen en el cuenca del río Cachimayu. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_camino"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_camino)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_camino/metadata.json"
    title: "Metadatos de geonode:criocachimayu_camino en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_camino/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cachimayu – Caminos_ Bolivia"
    alt_label:
      - "geonode:criocachimayu_camino"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_camino"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_camino/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1240638
      sha256: "84a17b03e160251b739143676fd4c4f924e03c029e73b6f98832155362a723d6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_camino/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3324345
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_camino/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 341402
      sha256: "c4485f433a6967848c4a984ccf49ec1a06392971482cee7364bf42f91721fe83"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_camino/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_camino/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_camino/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.862502, -19.28326, -65.15929, -18.699493]
---

# Plan Director Cuenca Río Cachimayu – Caminos_ Bolivia

El mapa muestra los caminos que existen en el cuenca del río Cachimayu. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:criocachimayu_camino`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_camino`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_camino)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4516
- **Extensión WGS84:** `[-65.862502, -19.28326, -65.15929, -18.699493]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_camino/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_camino) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_camino`).
[^metadata]: Metadatos de geonode:criocachimayu_camino en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_camino/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_camino/datapackage.json`).
