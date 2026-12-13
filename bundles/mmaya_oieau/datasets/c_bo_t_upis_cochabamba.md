---
type: "Dataset"
title: "BO_UP_Infraestructuras Cochabamba"
description: "Capa vectorial c_bo:t_upis_Cochabamba de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_upis_cochabamba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_upis_cochabamba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_cochabamba/metadata.json"
    title: "Metadatos de c_bo:t_upis_Cochabamba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_cochabamba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BO_UP_Infraestructuras Cochabamba"
    alt_label:
      - "c_bo:t_upis_Cochabamba"
      - "geodatosbolivia_mmaya_oieau_c_bo_t_upis_cochabamba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_upis_cochabamba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 294341
      sha256: "6f641b87ff8c7667a4ac8dfd25bf94e367246fca1cec6d171b679cb51d49a698"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_upis_cochabamba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4059886
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_upis_cochabamba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 106908
      sha256: "8092994242fa4605331915137dcdad83db309598988a34b37df3366a9a95ea96"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_cochabamba/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_cochabamba/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_cochabamba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.96133, -18.53471, -64.298256, -16.2804]
---

# BO_UP_Infraestructuras Cochabamba

Capa vectorial c_bo:t_upis_Cochabamba de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:t_upis_Cochabamba`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_t_upis_cochabamba`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_upis_cochabamba)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4349
- **Extensión WGS84:** `[-66.96133, -18.53471, -64.298256, -16.2804]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_cochabamba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_upis_cochabamba) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_upis_cochabamba`).
[^metadata]: Metadatos de c_bo:t_upis_Cochabamba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_cochabamba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_cochabamba/datapackage.json`).
