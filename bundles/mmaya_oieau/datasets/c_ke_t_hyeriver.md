---
type: "Dataset"
title: "KE_SW_SWOT reaches"
description: "Capa vectorial c_ke:t_hyeriver de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_t_hyeriver"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_t_hyeriver)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyeriver/metadata.json"
    title: "Metadatos de c_ke:t_hyeriver en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyeriver/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "KE_SW_SWOT reaches"
    alt_label:
      - "c_ke:t_hyeriver"
      - "geodatosbolivia_mmaya_oieau_c_ke_t_hyeriver"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_t_hyeriver/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1419495
      sha256: "a73a03280ddd388a15f27a1c574330168af2c1643e816d8f160ffc84e8b6af09"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_t_hyeriver/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2685034
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_t_hyeriver/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 92160
      sha256: "40bc28ab4ea99cab9f838454e03291303a727ac9f187fc2993ae44c916e97a93"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyeriver/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyeriver/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyeriver/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [33.929179, -3.19635, 41.903195, 4.539036]
---

# KE_SW_SWOT reaches

Capa vectorial c_ke:t_hyeriver de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_ke:t_hyeriver`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_ke_t_hyeriver`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_t_hyeriver)[^archive]
- **Fecha de archivado:** `2026-05-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 359
- **Extensión WGS84:** `[33.929179, -3.19635, 41.903195, 4.539036]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyeriver/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_t_hyeriver) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_t_hyeriver`).
[^metadata]: Metadatos de c_ke:t_hyeriver en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyeriver/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_hyeriver/datapackage.json`).
