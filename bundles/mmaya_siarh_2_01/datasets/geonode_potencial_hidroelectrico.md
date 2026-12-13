---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní – Potencial Hidroeléctrico"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante del potencial hidroeléctrico, en el marco del Plan Director de la Cuenca del Río Yapacaní."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_potencial_hidroelectrico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_potencial_hidroelectrico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencial_hidroelectrico/metadata.json"
    title: "Metadatos de geonode:potencial_hidroelectrico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencial_hidroelectrico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní – Potencial Hidroeléctrico"
    alt_label:
      - "geonode:potencial_hidroelectrico"
      - "geodatosbolivia_mmaya_siarh_2_geonode_potencial_hidroelectrico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_potencial_hidroelectrico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3008
      sha256: "c844edd0e10c91a23fe98711d625ccc064c2946e1c1f51719dfc043826804d09"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_potencial_hidroelectrico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3452
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_potencial_hidroelectrico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19013
      sha256: "a70508f84c99cb1b1418b99091b14adbfad942e879157c1239b998592a02e718"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencial_hidroelectrico/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencial_hidroelectrico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencial_hidroelectrico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.052166, -17.882208, -63.861596, -17.465846]
---

# Plan Director Cuenca Río Yapacaní – Potencial Hidroeléctrico

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante del potencial hidroeléctrico, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:potencial_hidroelectrico`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_potencial_hidroelectrico`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_potencial_hidroelectrico)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-64.052166, -17.882208, -63.861596, -17.465846]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencial_hidroelectrico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_potencial_hidroelectrico) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_potencial_hidroelectrico`).
[^metadata]: Metadatos de geonode:potencial_hidroelectrico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencial_hidroelectrico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_potencial_hidroelectrico/datapackage.json`).
