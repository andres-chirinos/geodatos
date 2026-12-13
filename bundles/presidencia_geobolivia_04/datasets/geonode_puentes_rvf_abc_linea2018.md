---
type: "Dataset"
title: "Puentes de la Red Vial Fundamental de Bolivia (líneas)_ 2018"
description: "El mapa presenta información sobre la ubicación de puentes que forman parte de la red vial fundamental del país, aproximadamente son 686 puentes, la longitud y ancho esta en metros, el código de ruta corresponde a la ruta donde se encuentra el puente. Los puentes son construcciones que permiten sal…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc_linea2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc_linea2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc_linea2018/metadata.json"
    title: "Metadatos de geonode:puentes_rvf_abc_linea2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc_linea2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puentes de la Red Vial Fundamental de Bolivia (líneas)_ 2018"
    alt_label:
      - "geonode:puentes_rvf_abc_linea2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc_linea2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc_linea2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 74208
      sha256: "6e3db75c189f34ca1020f0e2e13cda7364091b49e266135752ed58fdd9238045"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc_linea2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 257569
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc_linea2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38543
      sha256: "1272983f6c745def51255ece6be7a0eb1be4d018f5f2792ca850574cfab8ab0b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc_linea2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc_linea2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc_linea2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.321308, -22.717877, -58.431045, -10.962055]
---

# Puentes de la Red Vial Fundamental de Bolivia (líneas)_ 2018

El mapa presenta información sobre la ubicación de puentes que forman parte de la red vial fundamental del país, aproximadamente son 686 puentes, la longitud y ancho esta en metros, el código de ruta corresponde a la ruta donde se encuentra el puente. Los puentes son construcciones que permiten salvar los accidentes geográficos para una mejor estructuración del territorio nacional. Información obtenida por la Gerencia Nacional Técnica de la Administradora Boliviana de Carreteras (ABC), actualizado hasta diciembre del 2017.

## Ficha técnica

- **Capa original:** `geonode:puentes_rvf_abc_linea2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc_linea2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc_linea2018)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 686
- **Extensión WGS84:** `[-69.321308, -22.717877, -58.431045, -10.962055]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc_linea2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc_linea2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc_linea2018`).
[^metadata]: Metadatos de geonode:puentes_rvf_abc_linea2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc_linea2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc_linea2018/datapackage.json`).
