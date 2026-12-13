---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Alcantarillado Cuidad de Potosí"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Muestra el acceso a la red de alcantarillado de la ciudad de Potosí de la Cuenca del Rio Pampa Huari."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_aguas_servidas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_aguas_servidas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_aguas_servidas/metadata.json"
    title: "Metadatos de geonode:red_hidrica_aguas_servidas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_aguas_servidas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Alcantarillado Cuidad de Potosí"
    alt_label:
      - "geonode:red_hidrica_aguas_servidas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_aguas_servidas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_aguas_servidas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6409
      sha256: "cca2d47b9495ca277a60c0cdd5eb2f54837c6d862b432e393f07b4454f62447b"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_aguas_servidas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12141
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_aguas_servidas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20781
      sha256: "5829813210499b0b035b0613ba79f475efb3b7dd226afa424bf58432a1682cff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_aguas_servidas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_aguas_servidas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_aguas_servidas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.893928, -19.594738, -65.73675, -19.534522]
---

# Plan Director Cuenca Río Pampa Huari – Alcantarillado Cuidad de Potosí

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Muestra el acceso a la red de alcantarillado de la ciudad de Potosí de la Cuenca del Rio Pampa Huari.

## Ficha técnica

- **Capa original:** `geonode:red_hidrica_aguas_servidas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_aguas_servidas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_aguas_servidas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-65.893928, -19.594738, -65.73675, -19.534522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_aguas_servidas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_aguas_servidas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_aguas_servidas`).
[^metadata]: Metadatos de geonode:red_hidrica_aguas_servidas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_aguas_servidas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_aguas_servidas/datapackage.json`).
