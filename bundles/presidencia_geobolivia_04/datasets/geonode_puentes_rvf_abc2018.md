---
type: "Dataset"
title: "Puentes de la Red Vial Fundamental de Bolivia (punto)_ 2018"
description: "El mapa presenta información sobre la ubicación de puentes que forman parte de la red vial fundamental del país, de tipo punto ubicado en la mitad del puente, aproximadamente son 686 puentes, la longitud y ancho esta en metros, el código de ruta corresponde a la ruta donde se encuentra el puente. L…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc2018/metadata.json"
    title: "Metadatos de geonode:puentes_rvf_abc2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puentes de la Red Vial Fundamental de Bolivia (punto)_ 2018"
    alt_label:
      - "geonode:puentes_rvf_abc2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 52496
      sha256: "6ed9f42fbf77eb61599e1b436c2f299df0b404a0f4faa5e6bf9090fdfc4dd534"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 205277
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 54767
      sha256: "854a2ad8c6f47cf89de39c0f69ca2c25ff3e2f75a335559a1cb027755c44194b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.321227, -22.717821, -58.431125, -10.962107]
---

# Puentes de la Red Vial Fundamental de Bolivia (punto)_ 2018

El mapa presenta información sobre la ubicación de puentes que forman parte de la red vial fundamental del país, de tipo punto ubicado en la mitad del puente, aproximadamente son 686 puentes, la longitud y ancho esta en metros, el código de ruta corresponde a la ruta donde se encuentra el puente. Los puentes son construcciones que permiten salvar los accidentes geográficos para una mejor estructuración del territorio nacional. Información administrada por la Administradora Boliviana de Carreteras (ABC), elaborada por la Gerencia Nacional Tecnica, actualizado hasta diciembre del 2017.

## Ficha técnica

- **Capa original:** `geonode:puentes_rvf_abc2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc2018)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 686
- **Extensión WGS84:** `[-69.321227, -22.717821, -58.431125, -10.962107]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puentes_rvf_abc2018`).
[^metadata]: Metadatos de geonode:puentes_rvf_abc2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puentes_rvf_abc2018/datapackage.json`).
