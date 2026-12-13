---
type: "Dataset"
title: "Export_Output_ROCHA_geo"
description: "Capa vectorial c_bo_oac:Export_Output_ROCHA_geo de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_export_output_rocha_geo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_export_output_rocha_geo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_export_output_rocha_geo/metadata.json"
    title: "Metadatos de c_bo_oac:Export_Output_ROCHA_geo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_export_output_rocha_geo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Export_Output_ROCHA_geo"
    alt_label:
      - "c_bo_oac:Export_Output_ROCHA_geo"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_export_output_rocha_geo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_export_output_rocha_geo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1419437
      sha256: "0966ce8dd033ed341a4efef91eb98658a0c03c80ef20fce8006d58ed4c85dc47"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_export_output_rocha_geo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5005274
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_export_output_rocha_geo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 491341
      sha256: "de5a4b5a9f9d48f62591e9799cd2e3f48c56a32683337533b02dbaa340b39f85"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_export_output_rocha_geo/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_export_output_rocha_geo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_export_output_rocha_geo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.535833, -17.87, -65.573333, -17.230833]
---

# Export_Output_ROCHA_geo

Capa vectorial c_bo_oac:Export_Output_ROCHA_geo de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:Export_Output_ROCHA_geo`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_export_output_rocha_geo`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_export_output_rocha_geo)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-66.535833, -17.87, -65.573333, -17.230833]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_export_output_rocha_geo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_export_output_rocha_geo) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_export_output_rocha_geo`).
[^metadata]: Metadatos de c_bo_oac:Export_Output_ROCHA_geo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_export_output_rocha_geo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_export_output_rocha_geo/datapackage.json`).
