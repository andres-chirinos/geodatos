---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Área Protegida Departamental"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante del area protegida departamental, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ap_departamental"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ap_departamental)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ap_departamental/metadata.json"
    title: "Metadatos de geonode:ap_departamental en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ap_departamental/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Área Protegida Departamental"
    alt_label:
      - "geonode:ap_departamental"
      - "geodatosbolivia_mmaya_siarh_2_geonode_ap_departamental"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ap_departamental/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31521
      sha256: "65302e8dcd43b2507af949527eeeadde7fe0b3ee1e150f80b1c63844227474a9"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ap_departamental/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66085
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ap_departamental/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45249
      sha256: "8bb0d9490462b073791bea0df6d0ee036f5388e3129a24a5db9cfced40415a12"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ap_departamental/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ap_departamental/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ap_departamental/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.448407, -19.402967, -63.084526, -17.866646]
---

# Plan Director Cuenca Río Mizque - Área Protegida Departamental

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante del area protegida departamental, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:ap_departamental`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_ap_departamental`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ap_departamental)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.448407, -19.402967, -63.084526, -17.866646]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ap_departamental/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ap_departamental) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ap_departamental`).
[^metadata]: Metadatos de geonode:ap_departamental en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ap_departamental/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ap_departamental/datapackage.json`).
