---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande – Riesgos de Inundación"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación de las zonas de riesgo de inundación del Plan Director de la Cuenca del Rio Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_riks_inundacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_riks_inundacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riks_inundacion/metadata.json"
    title: "Metadatos de geonode:riks_inundacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riks_inundacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande – Riesgos de Inundación"
    alt_label:
      - "geonode:riks_inundacion"
      - "geodatosbolivia_mmaya_siarh_2_geonode_riks_inundacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_riks_inundacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1081795
      sha256: "5d5561056b81685762ee827bc5bd4b6c4aec0bc4c3effd7010e5afac6cd622f6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_riks_inundacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2936912
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_riks_inundacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 252581
      sha256: "dcf86c3c4a33168eeb07c1fcfa43f2ee26f26a473940ad3353cfc6ca335f279d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riks_inundacion/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riks_inundacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riks_inundacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.605166, -19.955416, -62.626795, -15.927965]
---

# Plan Director Cuenca Rio Grande – Riesgos de Inundación

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación de las zonas de riesgo de inundación del Plan Director de la Cuenca del Rio Grande.

## Ficha técnica

- **Capa original:** `geonode:riks_inundacion`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_riks_inundacion`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_riks_inundacion)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-66.605166, -19.955416, -62.626795, -15.927965]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riks_inundacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_riks_inundacion) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_riks_inundacion`).
[^metadata]: Metadatos de geonode:riks_inundacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riks_inundacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riks_inundacion/datapackage.json`).
