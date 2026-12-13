---
type: "Dataset"
title: "KE_AD_Administrative units"
description: "Capa vectorial c_ke:t_adreg de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_t_adreg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_t_adreg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_adreg/metadata.json"
    title: "Metadatos de c_ke:t_adreg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_adreg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "KE_AD_Administrative units"
    alt_label:
      - "c_ke:t_adreg"
      - "geodatosbolivia_mmaya_oieau_c_ke_t_adreg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_t_adreg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2101031
      sha256: "d8a675e960daf2c394490c507763e30e086dec36df7a1e96cf9152e354092244"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_t_adreg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9413008
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_t_adreg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 579547
      sha256: "87ffdc4bd47b93d2799bb5606c8f528d986f107e62dcb624f3fd2a3cc728212d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_adreg/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_adreg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_adreg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [33.910289, -4.67688, 41.906021, 5.414124]
---

# KE_AD_Administrative units

Capa vectorial c_ke:t_adreg de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_ke:t_adreg`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_ke_t_adreg`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_t_adreg)[^archive]
- **Fecha de archivado:** `2026-05-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 338
- **Extensión WGS84:** `[33.910289, -4.67688, 41.906021, 5.414124]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_adreg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_t_adreg) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_t_adreg`).
[^metadata]: Metadatos de c_ke:t_adreg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_adreg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_adreg/datapackage.json`).
