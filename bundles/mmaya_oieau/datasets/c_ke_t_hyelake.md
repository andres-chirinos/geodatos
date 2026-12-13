---
type: "Dataset"
title: "KE_SW_SWOT lakes"
description: "Capa vectorial c_ke:t_hyelake de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_t_hyelake"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_t_hyelake)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyelake/metadata.json"
    title: "Metadatos de c_ke:t_hyelake en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyelake/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "KE_SW_SWOT lakes"
    alt_label:
      - "c_ke:t_hyelake"
      - "geodatosbolivia_mmaya_oieau_c_ke_t_hyelake"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_t_hyelake/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1544143
      sha256: "b14e149f3ca1be361ec5e831ae519bb5f3455a48fc902f188a0e8963ee06e5d2"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_t_hyelake/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3059910
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_t_hyelake/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 93455
      sha256: "a95980017a419263220d0d469b1f29ce958726e2c1197a3c9cd3a02e3c948783"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyelake/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyelake/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyelake/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [33.910289, -4.450102, 41.06245, 4.56331]
---

# KE_SW_SWOT lakes

Capa vectorial c_ke:t_hyelake de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_ke:t_hyelake`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_ke_t_hyelake`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_t_hyelake)[^archive]
- **Fecha de archivado:** `2026-05-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 694
- **Extensión WGS84:** `[33.910289, -4.450102, 41.06245, 4.56331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyelake/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_t_hyelake) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_t_hyelake`).
[^metadata]: Metadatos de c_ke:t_hyelake en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyelake/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyelake/datapackage.json`).
