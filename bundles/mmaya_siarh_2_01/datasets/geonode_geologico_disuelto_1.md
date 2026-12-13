---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – geología"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las formaciones geológicas en la Cuenca de rio Pampa Huari como la formación aroifilla, Fm la puerta, Fm catavi, Fm capinota, Fm cayara, Fm el molino, Fm mira flores, Fm modragon, Fm cancañiri, Fm agua dulce."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geologico_disuelto_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_geologico_disuelto_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologico_disuelto_1/metadata.json"
    title: "Metadatos de geonode:geologico_disuelto_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologico_disuelto_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – geología"
    alt_label:
      - "geonode:geologico_disuelto_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_geologico_disuelto_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geologico_disuelto_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 91262
      sha256: "1c04a84b350d0bcca9d6e3da13173884e4216b453dc92c03e730984cc1c7bb79"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geologico_disuelto_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 260415
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geologico_disuelto_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 105253
      sha256: "30a514b04e1146b4a8e25dde6a9ef46e8da8d18b3201916c4fb6621f845f9c01"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologico_disuelto_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologico_disuelto_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologico_disuelto_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187806, -19.73484, -65.639033, -19.294271]
---

# Plan Director Cuenca Río Pampa Huari – geología

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las formaciones geológicas en la Cuenca de rio Pampa Huari como la formación aroifilla, Fm la puerta, Fm catavi, Fm capinota, Fm cayara, Fm el molino, Fm mira flores, Fm modragon, Fm cancañiri, Fm agua dulce.

## Ficha técnica

- **Capa original:** `geonode:geologico_disuelto_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_geologico_disuelto_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geologico_disuelto_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-66.187806, -19.73484, -65.639033, -19.294271]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologico_disuelto_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_geologico_disuelto_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geologico_disuelto_1`).
[^metadata]: Metadatos de geonode:geologico_disuelto_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologico_disuelto_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologico_disuelto_1/datapackage.json`).
