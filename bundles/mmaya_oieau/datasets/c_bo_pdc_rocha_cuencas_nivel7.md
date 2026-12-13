---
type: "Dataset"
title: "BO_SW_Rocha cuencas nivel 7"
description: "Capa vectorial c_bo:PDC_Rocha_cuencas_nivel7 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_cuencas_nivel7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_cuencas_nivel7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_cuencas_nivel7/metadata.json"
    title: "Metadatos de c_bo:PDC_Rocha_cuencas_nivel7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_cuencas_nivel7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BO_SW_Rocha cuencas nivel 7"
    alt_label:
      - "c_bo:PDC_Rocha_cuencas_nivel7"
      - "geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_cuencas_nivel7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_cuencas_nivel7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2724991
      sha256: "696b018f04b0205a04584c2ac2873d1e9eccfb96269051a9744ddc2977dc0ecc"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_cuencas_nivel7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9251669
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_cuencas_nivel7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 490674
      sha256: "853619440e6efb3dbb757b5d5449ee2019a551e44086b44fc07cda6b7824ae71"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_cuencas_nivel7/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_cuencas_nivel7/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_cuencas_nivel7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.53584, -17.870025, -65.573541, -17.23082]
---

# BO_SW_Rocha cuencas nivel 7

Capa vectorial c_bo:PDC_Rocha_cuencas_nivel7 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:PDC_Rocha_cuencas_nivel7`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_cuencas_nivel7`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_cuencas_nivel7)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 45
- **Extensión WGS84:** `[-66.53584, -17.870025, -65.573541, -17.23082]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_cuencas_nivel7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_cuencas_nivel7) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_pdc_rocha_cuencas_nivel7`).
[^metadata]: Metadatos de c_bo:PDC_Rocha_cuencas_nivel7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_cuencas_nivel7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_pdc_rocha_cuencas_nivel7/datapackage.json`).
