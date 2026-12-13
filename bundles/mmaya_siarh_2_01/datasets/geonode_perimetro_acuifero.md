---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó -Perimetro Acuifero"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicacion y la información relevante del perimetro acuifero, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_perimetro_acuifero"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_perimetro_acuifero)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_perimetro_acuifero/metadata.json"
    title: "Metadatos de geonode:perimetro_acuifero en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_perimetro_acuifero/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó -Perimetro Acuifero"
    alt_label:
      - "geonode:perimetro_acuifero"
      - "geodatosbolivia_mmaya_siarh_2_geonode_perimetro_acuifero"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_perimetro_acuifero/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11528
      sha256: "ee4308476447574b954e564d2ba3a7761de6049896cd48cc7009a96949c643c7"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_perimetro_acuifero/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21461
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_perimetro_acuifero/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33376
      sha256: "b0e924e7fe0000d2d1ff8c36bc91b38623e52de22b54b899201a369a06bbfbc4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_perimetro_acuifero/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_perimetro_acuifero/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_perimetro_acuifero/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.207592, -18.002774, -66.990356, -17.599109]
---

# Plan Director Cuenca Lago Poopó -Perimetro Acuifero

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicacion y la información relevante del perimetro acuifero, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:perimetro_acuifero`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_perimetro_acuifero`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_perimetro_acuifero)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-67.207592, -18.002774, -66.990356, -17.599109]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_perimetro_acuifero/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_perimetro_acuifero) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_perimetro_acuifero`).
[^metadata]: Metadatos de geonode:perimetro_acuifero en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_perimetro_acuifero/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_perimetro_acuifero/datapackage.json`).
