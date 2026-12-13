---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Perímetro Acuífero Challapampa, Bolivia"
description: "Información geoespacial del área del acuífero de Challapampa de la Cuenca del Lago Poopó. Dato del Viceministerio de Recursos Hídricos y Riego a septiembre 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_acuifero_challapampa_1b77f476"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_acuifero_challapampa_1b77f476)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_acuifero_challapampa_1b77f476/metadata.json"
    title: "Metadatos de geonode:cpoopo_acuifero_challapampa_1b77f476 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_acuifero_challapampa_1b77f476/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Perímetro Acuífero Challapampa, Bolivia"
    alt_label:
      - "geonode:cpoopo_acuifero_challapampa_1b77f476"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_acuifero_challapampa_1b77f476"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_acuifero_challapampa_1b77f476/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11294
      sha256: "2f8d71cda1670d1d18a694e8d4fe4b0d95730bf304b75f66c1387933e46078ab"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_acuifero_challapampa_1b77f476/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21291
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_acuifero_challapampa_1b77f476/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26147
      sha256: "37d26182a0b3b6cef5525f2638b52d4725fce5dbd8c383072bf89ce3bf410ee6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_acuifero_challapampa_1b77f476/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_acuifero_challapampa_1b77f476/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_acuifero_challapampa_1b77f476/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.207592, -18.002774, -66.990356, -17.599109]
---

# Plan Director Cuenca Lago Poopó - Perímetro Acuífero Challapampa, Bolivia

Información geoespacial del área del acuífero de Challapampa de la Cuenca del Lago Poopó. Dato del Viceministerio de Recursos Hídricos y Riego a septiembre 2016.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_acuifero_challapampa_1b77f476`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_acuifero_challapampa_1b77f476`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_acuifero_challapampa_1b77f476)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.207592, -18.002774, -66.990356, -17.599109]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_acuifero_challapampa_1b77f476/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_acuifero_challapampa_1b77f476) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_acuifero_challapampa_1b77f476`).
[^metadata]: Metadatos de geonode:cpoopo_acuifero_challapampa_1b77f476 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_acuifero_challapampa_1b77f476/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_acuifero_challapampa_1b77f476/datapackage.json`).
