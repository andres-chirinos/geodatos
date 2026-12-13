---
type: "Dataset"
title: "Plan Director Cuenca Río Azero – Caminos"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación e información relevante de las Vías de acceso del Plan Director de la Cuenca del Río Azero."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcra_caminos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcra_caminos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_caminos/metadata.json"
    title: "Metadatos de geonode:pdcra_caminos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_caminos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero – Caminos"
    alt_label:
      - "geonode:pdcra_caminos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcra_caminos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcra_caminos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1307032
      sha256: "d0dd094b0e2273b33af3162648dd2bb5864c71d0035d118ade3342eb68a409d6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcra_caminos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3678263
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcra_caminos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 297944
      sha256: "7461cdaf7b17bb5ce7d245c1f5baae6c6c1de8689c6a138b3c295b30d3bb265d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_caminos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_caminos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_caminos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.662706, -20.106578, -63.935505, -18.973054]
---

# Plan Director Cuenca Río Azero – Caminos

PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación e información relevante de las Vías de acceso del Plan Director de la Cuenca del Río Azero.

## Ficha técnica

- **Capa original:** `geonode:pdcra_caminos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcra_caminos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcra_caminos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2592
- **Extensión WGS84:** `[-64.662706, -20.106578, -63.935505, -18.973054]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_caminos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcra_caminos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcra_caminos`).
[^metadata]: Metadatos de geonode:pdcra_caminos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_caminos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_caminos/datapackage.json`).
