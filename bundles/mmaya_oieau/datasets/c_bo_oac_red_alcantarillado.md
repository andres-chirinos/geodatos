---
type: "Dataset"
title: "OAC_INFR_Reseau_assainissement"
description: "Capa vectorial c_bo_oac:Red_alcantarillado de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_red_alcantarillado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_red_alcantarillado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_alcantarillado/metadata.json"
    title: "Metadatos de c_bo_oac:Red_alcantarillado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_alcantarillado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_INFR_Reseau_assainissement"
    alt_label:
      - "c_bo_oac:Red_alcantarillado"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_red_alcantarillado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_red_alcantarillado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2711064
      sha256: "f95fb2762af12a726e613302f65e60799c91e27ac1903a493c1e648ffc15c352"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_red_alcantarillado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31814319
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_red_alcantarillado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 946330
      sha256: "d6a14b0475ae1cd898277579bc47c83b18d23b2e6844d8efa1dd8cebf98ce90f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_alcantarillado/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_alcantarillado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_alcantarillado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.387398, -17.480935, -65.985842, -17.320162]
---

# OAC_INFR_Reseau_assainissement

Capa vectorial c_bo_oac:Red_alcantarillado de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:Red_alcantarillado`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_red_alcantarillado`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_red_alcantarillado)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 34990
- **Extensión WGS84:** `[-66.387398, -17.480935, -65.985842, -17.320162]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_alcantarillado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_red_alcantarillado) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_red_alcantarillado`).
[^metadata]: Metadatos de c_bo_oac:Red_alcantarillado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_alcantarillado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_red_alcantarillado/datapackage.json`).
