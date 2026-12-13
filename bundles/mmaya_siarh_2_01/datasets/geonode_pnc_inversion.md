---
type: "Dataset"
title: "Proyectos MIC Inversión"
description: "Muestra la distribución de proyectos MIC encarados por el Plan Nacional de Cuencas."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pnc_inversion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pnc_inversion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_inversion/metadata.json"
    title: "Metadatos de geonode:pnc_inversion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_inversion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos MIC Inversión"
    alt_label:
      - "geonode:pnc_inversion"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pnc_inversion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pnc_inversion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1860622
      sha256: "1113dc869876b4259c43b3a78e1cf4cf5f8c7d923897f1cab900f44a788db31a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pnc_inversion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4131336
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pnc_inversion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 107140
      sha256: "eb1e94f4f7841aa927cb26694fb53e4a83a3e788ee5be14698e5ca2000c5a6af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_inversion/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_inversion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_inversion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.287849, -22.077366, -63.418764, -10.76544]
---

# Proyectos MIC Inversión

Muestra la distribución de proyectos MIC encarados por el Plan Nacional de Cuencas.

## Ficha técnica

- **Capa original:** `geonode:pnc_inversion`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pnc_inversion`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pnc_inversion)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 76
- **Extensión WGS84:** `[-69.287849, -22.077366, -63.418764, -10.76544]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_inversion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pnc_inversion) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pnc_inversion`).
[^metadata]: Metadatos de geonode:pnc_inversion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_inversion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_inversion/datapackage.json`).
