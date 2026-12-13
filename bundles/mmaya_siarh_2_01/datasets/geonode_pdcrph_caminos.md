---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Caminos"
description: "PDCRPH (Plan Director de la Cuenca Río Pampa Huari). Muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río Pampa Huari."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrph_caminos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrph_caminos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrph_caminos/metadata.json"
    title: "Metadatos de geonode:pdcrph_caminos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrph_caminos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Caminos"
    alt_label:
      - "geonode:pdcrph_caminos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcrph_caminos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrph_caminos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 639473
      sha256: "a583c5c1ea87659cb4d84900e8ed19a00a78ec4c1fc79781f43fc977b5e3d465"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrph_caminos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1993715
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrph_caminos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 271189
      sha256: "7857571be74faecf803daaba9666462a02e29ab247b03ce8ba55b45053f4482d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrph_caminos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrph_caminos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrph_caminos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.016841, -19.752337, -65.641076, -19.256747]
---

# Plan Director Cuenca Río Pampa Huari - Caminos

PDCRPH (Plan Director de la Cuenca Río Pampa Huari). Muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río Pampa Huari.

## Ficha técnica

- **Capa original:** `geonode:pdcrph_caminos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcrph_caminos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrph_caminos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3112
- **Extensión WGS84:** `[-66.016841, -19.752337, -65.641076, -19.256747]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrph_caminos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrph_caminos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrph_caminos`).
[^metadata]: Metadatos de geonode:pdcrph_caminos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrph_caminos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrph_caminos/datapackage.json`).
