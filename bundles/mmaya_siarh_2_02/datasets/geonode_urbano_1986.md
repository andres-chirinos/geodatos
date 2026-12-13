---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha -Crecemiento Urbano 1986"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la georreferenciación del crecimiento urbano del año 1986 en la cuenca, en el área del Plan Director de la Cuenca del Río Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_urbano_1986"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_urbano_1986)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1986/metadata.json"
    title: "Metadatos de geonode:urbano_1986 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1986/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha -Crecemiento Urbano 1986"
    alt_label:
      - "geonode:urbano_1986"
      - "geodatosbolivia_mmaya_siarh_2_geonode_urbano_1986"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_urbano_1986/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15449
      sha256: "3b48953b2193b70b847ed8df308b64551e270029dab3eb2ea7804390c9086a92"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_urbano_1986/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32394
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_urbano_1986/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29843
      sha256: "4bf1b1c2e7fcaacbd7e8e600bc91bb0bd53dc3164a9d0a22cd08d7f8f3bc23f8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1986/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1986/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1986/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.360923, -17.821472, -65.719986, -17.331552]
---

# Plan Director Cuenca Río Rocha -Crecemiento Urbano 1986

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la georreferenciación del crecimiento urbano del año 1986 en la cuenca, en el área del Plan Director de la Cuenca del Río Rocha.

## Ficha técnica

- **Capa original:** `geonode:urbano_1986`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_urbano_1986`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_urbano_1986)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-66.360923, -17.821472, -65.719986, -17.331552]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1986/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_urbano_1986) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_urbano_1986`).
[^metadata]: Metadatos de geonode:urbano_1986 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1986/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1986/datapackage.json`).
