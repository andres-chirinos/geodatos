---
type: "Dataset"
title: "department"
description: "Capa vectorial bo_satd_katari:department de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_department"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_bo_satd_katari_department)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_department/metadata.json"
    title: "Metadatos de bo_satd_katari:department en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_department/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "department"
    alt_label:
      - "bo_satd_katari:department"
      - "geodatosbolivia_mmaya_oieau_bo_satd_katari_department"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_department/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1971086
      sha256: "e24c85e55d6fac88fd87d8568607ee1f83689364b6cba6a2e0dd8b60008fabf9"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_department/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5559253
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_department/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 307258
      sha256: "4c953ebf62a3459408b8c886939122af85c7344beac1f72b38a2234a75a09226"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_department/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_department/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_department/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645028, -22.90645, -57.454643, -9.669519]
---

# department

Capa vectorial bo_satd_katari:department de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bo_satd_katari:department`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_bo_satd_katari_department`](https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_department)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-69.645028, -22.90645, -57.454643, -9.669519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_department/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_bo_satd_katari_department) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_department`).
[^metadata]: Metadatos de bo_satd_katari:department en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_department/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_department/datapackage.json`).
