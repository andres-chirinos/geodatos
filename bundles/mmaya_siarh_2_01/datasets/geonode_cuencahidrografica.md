---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Cuencas Hidrograficas"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra las cuencas hidrograficas delimitadas y coodificadas por el metodo pfafstetter, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencahidrografica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuencahidrografica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencahidrografica/metadata.json"
    title: "Metadatos de geonode:cuencahidrografica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencahidrografica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Cuencas Hidrograficas"
    alt_label:
      - "geonode:cuencahidrografica"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuencahidrografica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencahidrografica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2884692
      sha256: "98015168d0f7b2e87a2ebaf319a268cea1483e6dbb70702fc2bb983579cf5574"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencahidrografica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8828999
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencahidrografica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 509226
      sha256: "e545b062cc1041880153d4b5d58171fb918884c8cd5e52e5ef77a4dcd2f8c130"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencahidrografica/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencahidrografica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencahidrografica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231555, -17.059176, -68.063692, -15.954507]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Cuencas Hidrograficas

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra las cuencas hidrograficas delimitadas y coodificadas por el metodo pfafstetter, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:cuencahidrografica`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuencahidrografica`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencahidrografica)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 147
- **Extensión WGS84:** `[-69.231555, -17.059176, -68.063692, -15.954507]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencahidrografica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuencahidrografica) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencahidrografica`).
[^metadata]: Metadatos de geonode:cuencahidrografica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencahidrografica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencahidrografica/datapackage.json`).
