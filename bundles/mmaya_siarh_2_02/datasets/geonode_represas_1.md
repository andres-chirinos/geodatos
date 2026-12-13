---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Represas"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Muestra la ubicación espacial de las represas que se encuentran dentro de la cuenca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_represas_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_represas_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_represas_1/metadata.json"
    title: "Metadatos de geonode:represas_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_represas_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Represas"
    alt_label:
      - "geonode:represas_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_represas_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_represas_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6135
      sha256: "bb9e90f2a49744dd2e18109dbe9588ecc4a1ba84b883a9747884e40b4679ea0d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_represas_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11452
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_represas_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24878
      sha256: "c8910a259db47faa560a980f4aa5f9db5d3e1d9f67f3e52b8a9a8dc599f30938"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_represas_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_represas_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_represas_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.9592, -19.6606, -65.6861, -19.422711]
---

# Plan Director Cuenca Río Pampa Huari – Represas

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Muestra la ubicación espacial  de las represas que se encuentran dentro de la cuenca.

## Ficha técnica

- **Capa original:** `geonode:represas_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_represas_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_represas_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-65.9592, -19.6606, -65.6861, -19.422711]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_represas_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_represas_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_represas_1`).
[^metadata]: Metadatos de geonode:represas_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_represas_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_represas_1/datapackage.json`).
