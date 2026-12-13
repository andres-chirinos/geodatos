---
type: "Dataset"
title: "Puentes de la Red Vial Fundamental de Bolivia (líneas) (2018)"
description: "Información geoespacial sobre la ubicación de puentes que forman parte de la red vial fundamental del país, aproximadamente son 686 puentes, la longitud y ancho esta en metros, el código de ruta corresponde a la ruta donde se encuentra el puente. Los puentes son construcciones que permiten salvar l…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc_linea2018_b960f3bc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc_linea2018_b960f3bc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc_linea2018_b960f3bc/metadata.json"
    title: "Metadatos de geonode:puentes_rvf_abc_linea2018_b960f3bc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc_linea2018_b960f3bc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puentes de la Red Vial Fundamental de Bolivia (líneas) (2018)"
    alt_label:
      - "geonode:puentes_rvf_abc_linea2018_b960f3bc"
      - "geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc_linea2018_b960f3bc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc_linea2018_b960f3bc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 68255
      sha256: "44adbed91245fa0b4c35b4402079d28d4eabafcfd96d0bb2bfd7178742078b4c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc_linea2018_b960f3bc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 267751
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc_linea2018_b960f3bc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38543
      sha256: "1272983f6c745def51255ece6be7a0eb1be4d018f5f2792ca850574cfab8ab0b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc_linea2018_b960f3bc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc_linea2018_b960f3bc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc_linea2018_b960f3bc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.321308, -22.717877, -58.431045, -10.962055]
---

# Puentes de la Red Vial Fundamental de Bolivia (líneas) (2018)

Información geoespacial sobre la ubicación de puentes que forman parte de la red vial fundamental del país, aproximadamente son 686 puentes, la longitud y ancho esta en metros, el código de ruta corresponde a la ruta donde se encuentra el puente. Los puentes son construcciones que permiten salvar los accidentes geográficos para una mejor estructuración del territorio nacional. Información obtenida por la Gerencia Nacional Técnica de la Administradora Boliviana de Carreteras (ABC), actualizado hasta diciembre del 2017.

## Ficha técnica

- **Capa original:** `geonode:puentes_rvf_abc_linea2018_b960f3bc`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc_linea2018_b960f3bc`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc_linea2018_b960f3bc)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 686
- **Extensión WGS84:** `[-69.321308, -22.717877, -58.431045, -10.962055]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc_linea2018_b960f3bc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc_linea2018_b960f3bc) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puentes_rvf_abc_linea2018_b960f3bc`).
[^metadata]: Metadatos de geonode:puentes_rvf_abc_linea2018_b960f3bc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc_linea2018_b960f3bc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puentes_rvf_abc_linea2018_b960f3bc/datapackage.json`).
