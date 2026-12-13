---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Centros Poblados"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de los centros poblados, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centrospoblados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centrospoblados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centrospoblados/metadata.json"
    title: "Metadatos de geonode:centrospoblados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centrospoblados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Centros Poblados"
    alt_label:
      - "geonode:centrospoblados"
      - "geodatosbolivia_mmaya_siarh_2_geonode_centrospoblados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centrospoblados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2227
      sha256: "3e91f784cea0dbede3b48797706f8d68280ff9306056a8f7521f161f8104132f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centrospoblados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1374
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centrospoblados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18149
      sha256: "ed5b5507c3129666e36237a3f3e94c45366f42aa4396591afe7482deb925475d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centrospoblados/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centrospoblados/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centrospoblados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.342824, -18.201661, -64.43223, -17.736113]
---

# Plan Director Cuenca Río Mizque - Centros Poblados

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de los centros poblados, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:centrospoblados`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_centrospoblados`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centrospoblados)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-65.342824, -18.201661, -64.43223, -17.736113]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centrospoblados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centrospoblados) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centrospoblados`).
[^metadata]: Metadatos de geonode:centrospoblados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centrospoblados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centrospoblados/datapackage.json`).
