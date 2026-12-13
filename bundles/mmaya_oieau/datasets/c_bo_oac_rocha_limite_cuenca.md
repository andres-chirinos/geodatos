---
type: "Dataset"
title: "OAC_SW_ROCHA limite cuenca"
description: "Capa vectorial c_bo_oac:ROCHA_Limite_Cuenca de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_limite_cuenca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_limite_cuenca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_limite_cuenca/metadata.json"
    title: "Metadatos de c_bo_oac:ROCHA_Limite_Cuenca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_limite_cuenca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_SW_ROCHA limite cuenca"
    alt_label:
      - "c_bo_oac:ROCHA_Limite_Cuenca"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_limite_cuenca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_limite_cuenca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11386
      sha256: "d050b5baf0d93747d678e54e02956311f2500146fbe65d0f138d6b80ec8d2a8d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_limite_cuenca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 86580
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_limite_cuenca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32489
      sha256: "40af91b2c05ebc42fe2db2b9c23bb46e51e42c690348a307ac84ba48d60cf0e7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_limite_cuenca/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_limite_cuenca/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_limite_cuenca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.535833, -17.87, -65.573333, -17.230833]
---

# OAC_SW_ROCHA limite cuenca

Capa vectorial c_bo_oac:ROCHA_Limite_Cuenca de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:ROCHA_Limite_Cuenca`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_limite_cuenca`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_limite_cuenca)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.535833, -17.87, -65.573333, -17.230833]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_limite_cuenca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_limite_cuenca) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_limite_cuenca`).
[^metadata]: Metadatos de c_bo_oac:ROCHA_Limite_Cuenca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_limite_cuenca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_limite_cuenca/datapackage.json`).
