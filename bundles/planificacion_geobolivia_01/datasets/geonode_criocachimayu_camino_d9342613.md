---
type: "Dataset"
title: "Plan Director Cuenca Río Cachimayu – Caminos, Bolivia"
description: "Información geoespacial de los caminos que existen en el cuenca del río Cachimayu. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_camino_d9342613"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_camino_d9342613)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_camino_d9342613/metadata.json"
    title: "Metadatos de geonode:criocachimayu_camino_d9342613 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_camino_d9342613/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cachimayu – Caminos, Bolivia"
    alt_label:
      - "geonode:criocachimayu_camino_d9342613"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_camino_d9342613"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_camino_d9342613/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1051174
      sha256: "7951cd4869660db4846d7df14da4e751a995ec467db65c75c551c1e465d3f9e6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_camino_d9342613/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3395494
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_camino_d9342613/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 341402
      sha256: "c4485f433a6967848c4a984ccf49ec1a06392971482cee7364bf42f91721fe83"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_camino_d9342613/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_camino_d9342613/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_camino_d9342613/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.862502, -19.28326, -65.15929, -18.699493]
---

# Plan Director Cuenca Río Cachimayu – Caminos, Bolivia

Información geoespacial de los caminos que existen en el cuenca del río Cachimayu. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:criocachimayu_camino_d9342613`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_camino_d9342613`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_camino_d9342613)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4516
- **Extensión WGS84:** `[-65.862502, -19.28326, -65.15929, -18.699493]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_camino_d9342613/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_camino_d9342613) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_camino_d9342613`).
[^metadata]: Metadatos de geonode:criocachimayu_camino_d9342613 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_camino_d9342613/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_camino_d9342613/datapackage.json`).
