---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Caminos"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información relevante de las Vías de acceso del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrgu_caminos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrgu_caminos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrgu_caminos/metadata.json"
    title: "Metadatos de geonode:pdcrgu_caminos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrgu_caminos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Caminos"
    alt_label:
      - "geonode:pdcrgu_caminos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcrgu_caminos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrgu_caminos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1244093
      sha256: "bc9223503fa8be836f29f256798dd111ad7dc2e5263f4595453cbc7ddebd5333"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrgu_caminos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4160266
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrgu_caminos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 464734
      sha256: "1516a0a8f9fc4d32ee462dbed607f90a993e7c9f63015243fd7ded952555446c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrgu_caminos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrgu_caminos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrgu_caminos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.09774, -22.064178, -64.400249, -21.20624]
---

# Plan Director Cuenca Río Guadalquivir - Caminos

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información relevante de las Vías de acceso del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:pdcrgu_caminos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcrgu_caminos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrgu_caminos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6358
- **Extensión WGS84:** `[-65.09774, -22.064178, -64.400249, -21.20624]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrgu_caminos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrgu_caminos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrgu_caminos`).
[^metadata]: Metadatos de geonode:pdcrgu_caminos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrgu_caminos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrgu_caminos/datapackage.json`).
